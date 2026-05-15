# scheduler.py - 공지 자동 생성 및 Slack 전송 스케줄러

import schedule
import time
from datetime import datetime

from app.participants import load_participants
from app.matcher import create_matches
from app.topics import generate_topic
from app.history import add_match_record, add_topic_record
from app.main import build_notice
from app.slack_sender import send_to_slack
from app.utils import next_meeting_date, load_json, get_data_path

CONFIG_FILE = get_data_path("config.json")


def run_job():
    """공지 생성 + Slack 전송 작업 (스케줄러 또는 수동 실행)"""
    print(f"\n[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] 작업 시작...")

    participants = load_participants()
    if len(participants) < 2:
        print("⚠️  참여자가 2명 미만입니다. 참여자를 먼저 추가해주세요.")
        return

    pairs = create_matches(participants)
    topic_data = generate_topic()
    meeting_date = next_meeting_date()
    notice = build_notice(meeting_date, topic_data, pairs)

    print("\n" + "=" * 45)
    print(notice)
    print("=" * 45 + "\n")

    success = send_to_slack(notice)

    if success:
        add_match_record(pairs)
        add_topic_record(topic_data["topic"], topic_data["questions"])
        print(f"✅ Slack 전송 완료 & 기록 저장! ({datetime.now().strftime('%H:%M:%S')})")
    else:
        print("❌ Slack 전송 실패 (기록은 저장하지 않음)")


def run_scheduler(interval_minutes=None):
    """
    스케줄러를 시작합니다.

    interval_minutes: 숫자를 넣으면 N분마다 반복 (테스트용)
                      None이면 config.json의 요일/시간으로 실제 운영
    """
    config = load_json(CONFIG_FILE, default={})
    day = config.get("schedule_day", "monday")
    time_str = config.get("schedule_time", "09:00")

    schedule.clear()  # 기존 스케줄 초기화

    if interval_minutes:
        print(f"🔧 테스트 모드: {interval_minutes}분마다 실행")
        print("   지금 바로 1회 실행 후 반복합니다.")
        print("   Ctrl+C 로 중지\n")
        run_job()  # 즉시 1회 실행
        schedule.every(interval_minutes).minutes.do(run_job)
    else:
        print(f"📅 운영 모드: 매주 {day} {time_str} 실행")
        print("   Ctrl+C 로 중지\n")
        getattr(schedule.every(), day).at(time_str).do(run_job)

    try:
        while True:
            schedule.run_pending()
            time.sleep(10)  # 10초마다 스케줄 체크
    except KeyboardInterrupt:
        print("\n스케줄러를 종료합니다. 👋")
