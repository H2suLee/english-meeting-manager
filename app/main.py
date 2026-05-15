# main.py - 프로그램 메인 파일 (메뉴 및 전체 흐름 제어)

import sys
import os

# 어느 위치에서 실행해도 import가 잘 되도록 프로젝트 루트를 Python 경로에 추가
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.participants import (
    load_participants, add_participant, remove_participant, list_participants
)
from app.matcher import create_matches, format_matches
from app.topics import generate_topic
from app.history import add_match_record, add_topic_record, show_recent_topics
from app.clipboard import copy_to_clipboard
from app.slack_sender import send_to_slack
from app.utils import today_str, next_meeting_date, print_separator


# ─── 공지 생성 ─────────────────────────────────────────────────

def build_notice(meeting_date, topic_data, pairs):
    """매칭 결과와 주제를 조합하여 카카오톡 공지 메시지를 만듭니다."""
    lines = []
    lines.append("[이번주 영어회화 공지 ☕]")
    lines.append("")
    lines.append("🗓 날짜:")
    lines.append(f"{meeting_date}")
    lines.append("")
    lines.append("🎯 Topic:")
    lines.append(f'"{topic_data["topic"]}"')
    lines.append("")
    lines.append("💬 Discussion Questions:")
    for i, question in enumerate(topic_data["questions"], 1):
        lines.append(f"{i}. {question}")
    lines.append("")
    lines.append("🤝 Match")
    for pair in pairs:
        lines.append(" - ".join(pair))
    lines.append("")
    lines.append("즐거운 대화 되세요 😀")

    return "\n".join(lines)


# ─── 메뉴별 기능 함수 ──────────────────────────────────────────

def menu_create_matches():
    """[1] 이번 주 매칭 생성"""
    participants = load_participants()

    if len(participants) < 2:
        print("\n⚠️  참여자가 2명 이상이어야 매칭이 가능합니다.")
        print("   메뉴 4번으로 참여자를 먼저 추가해주세요.")
        return None

    print(f"\n총 {len(participants)}명을 매칭합니다...")
    pairs = create_matches(participants)

    if not pairs:
        return None

    print("\n🤝 이번 주 매칭 결과:")
    print_separator()
    print(format_matches(pairs))
    print_separator()

    answer = input("\n이 매칭을 기록에 저장할까요? (y/n): ").strip().lower()
    if answer == "y":
        add_match_record(pairs)
        print("✅ 매칭 기록 저장 완료!")

    return pairs


def menu_create_topic():
    """[2] 이번 주 주제 생성"""
    topic_data = generate_topic()

    print(f"\n🎯 이번 주 Topic:")
    print_separator()
    print(f'"{topic_data["topic"]}"')
    print()
    print("💬 Discussion Questions:")
    for i, question in enumerate(topic_data["questions"], 1):
        print(f"  {i}. {question}")
    print_separator()

    answer = input("\n이 주제를 기록에 저장할까요? (y/n): ").strip().lower()
    if answer == "y":
        add_topic_record(topic_data["topic"], topic_data["questions"])
        print("✅ 주제 기록 저장 완료!")

    return topic_data


def menu_full_notice():
    """[3] 매칭 + 주제 + 공지 자동 생성 후 클립보드 복사"""
    participants = load_participants()

    if len(participants) < 2:
        print("\n⚠️  참여자가 2명 이상이어야 합니다.")
        print("   메뉴 4번으로 참여자를 먼저 추가해주세요.")
        return

    print("\n⏳ 매칭과 주제를 생성 중입니다...")

    pairs = create_matches(participants)
    topic_data = generate_topic()
    meeting_date = next_meeting_date()

    notice = build_notice(meeting_date, topic_data, pairs)

    print("\n" + "=" * 45)
    print(notice)
    print("=" * 45)

    answer = input("\n저장하고 클립보드에 복사할까요? (y/n): ").strip().lower()
    if answer == "y":
        add_match_record(pairs)
        add_topic_record(topic_data["topic"], topic_data["questions"])
        copied = copy_to_clipboard(notice)
        if copied:
            print("✅ 기록 저장 완료 & 클립보드에 복사되었습니다!")
            print("   카카오톡을 열고 Ctrl+V 로 붙여넣기 하세요.")
        else:
            print("✅ 기록 저장 완료! (클립보드 복사는 실패했습니다)")


def menu_send_slack():
    """[4] Slack으로 즉시 전송"""
    participants = load_participants()

    if len(participants) < 2:
        print("\n⚠️  참여자가 2명 이상이어야 합니다.")
        return

    pairs = create_matches(participants)
    topic_data = generate_topic()
    meeting_date = next_meeting_date()
    notice = build_notice(meeting_date, topic_data, pairs)

    print("\n" + "=" * 45)
    print(notice)
    print("=" * 45)

    answer = input("\nSlack으로 전송할까요? (y/n): ").strip().lower()
    if answer == "y":
        success = send_to_slack(notice)
        if success:
            add_match_record(pairs)
            add_topic_record(topic_data["topic"], topic_data["questions"])
            print("✅ Slack 전송 완료 & 기록 저장!")
        # 클립보드에도 복사
        copy_to_clipboard(notice)


def menu_add_participant():
    """[4] 참여자 추가"""
    name = input("\n추가할 참여자 이름(닉네임): ").strip()
    if name:
        add_participant(name)
    else:
        print("이름을 입력해주세요.")


def menu_remove_participant():
    """[5] 참여자 삭제"""
    list_participants()
    name = input("\n삭제할 참여자 이름: ").strip()
    if name:
        remove_participant(name)
    else:
        print("이름을 입력해주세요.")


# ─── 화면 출력 헬퍼 ────────────────────────────────────────────

def show_header():
    """프로그램 시작 시 상단 헤더를 출력합니다."""
    print_separator("=", 45)
    print("     영어회화 오픈채팅방 매니저")
    print(f"     오늘 날짜: {today_str()}")
    print_separator("=", 45)


def show_menu():
    """메인 메뉴를 출력합니다."""
    print("\n📌 메뉴를 선택하세요")
    print_separator("-", 38)
    print("  1. 매칭 생성")
    print("  2. 주제 생성")
    print("  3. 전체 공지 생성 (매칭 + 주제 + 복사)")
    print("  4. Slack으로 즉시 전송")
    print("  5. 참여자 추가")
    print("  6. 참여자 삭제")
    print("  7. 참여자 목록 보기")
    print("  8. 최근 사용 주제 보기")
    print("  0. 종료")
    print_separator("-", 38)


# ─── 메인 루프 ─────────────────────────────────────────────────

def run():
    """프로그램을 시작하고 메뉴 루프를 실행합니다."""
    show_header()
    show_recent_topics(count=3)  # 시작 시 최근 주제 미리 보기

    while True:
        show_menu()

        try:
            choice = input("번호 입력 (0~7): ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n프로그램을 종료합니다. 👋")
            break

        if choice == "1":
            menu_create_matches()
        elif choice == "2":
            menu_create_topic()
        elif choice == "3":
            menu_full_notice()
        elif choice == "4":
            menu_send_slack()
        elif choice == "5":
            menu_add_participant()
        elif choice == "6":
            menu_remove_participant()
        elif choice == "7":
            list_participants()
        elif choice == "8":
            show_recent_topics(count=10)
        elif choice == "0":
            print("\n프로그램을 종료합니다. 👋")
            break
        else:
            print("⚠️  잘못된 입력입니다. 0에서 8 사이의 숫자를 입력해주세요.")


if __name__ == "__main__":
    run()
