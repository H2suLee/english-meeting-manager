# history.py - 매칭 기록 및 주제 기록 관리

from datetime import datetime, timedelta
from app.utils import get_data_path, load_json, save_json, today_str

MATCH_HISTORY_FILE = get_data_path("match_history.json")
TOPIC_HISTORY_FILE = get_data_path("topic_history.json")


# ─── 매칭 기록 ───────────────────────────────────────────────

def load_match_history():
    """매칭 기록 전체를 불러옵니다."""
    return load_json(MATCH_HISTORY_FILE, default=[])


def save_match_history(history):
    """매칭 기록을 파일에 저장합니다."""
    save_json(MATCH_HISTORY_FILE, history)


def add_match_record(pairs):
    """오늘 날짜로 매칭 결과를 기록에 추가합니다."""
    history = load_match_history()
    record = {
        "date": today_str(),
        "pairs": pairs
    }
    history.append(record)
    save_match_history(history)


def get_recent_pairs(weeks=3):
    """
    최근 N주 내의 매칭 쌍을 반환합니다.
    반환값: frozenset 집합 (순서 무관하게 같은 쌍으로 처리)
    """
    history = load_match_history()
    cutoff = datetime.today() - timedelta(weeks=weeks)
    recent_pairs = set()

    for record in history:
        try:
            record_date = datetime.strptime(record["date"], "%Y-%m-%d")
        except (ValueError, KeyError):
            continue

        if record_date >= cutoff:
            for pair in record.get("pairs", []):
                if len(pair) >= 2:
                    # frozenset으로 저장하면 순서가 달라도 같은 쌍으로 인식
                    key = frozenset(pair)
                    recent_pairs.add(key)

    return recent_pairs


# ─── 주제 기록 ───────────────────────────────────────────────

def load_topic_history():
    """주제 기록 전체를 불러옵니다."""
    return load_json(TOPIC_HISTORY_FILE, default=[])


def save_topic_history(history):
    """주제 기록을 파일에 저장합니다."""
    save_json(TOPIC_HISTORY_FILE, history)


def add_topic_record(topic, questions):
    """오늘 날짜로 주제를 기록에 추가합니다."""
    history = load_topic_history()
    record = {
        "date": today_str(),
        "topic": topic,
        "questions": questions
    }
    history.append(record)
    save_topic_history(history)


def get_recent_topics(weeks=8):
    """최근 N주 내에 사용된 주제 텍스트 목록을 반환합니다."""
    history = load_topic_history()
    cutoff = datetime.today() - timedelta(weeks=weeks)
    recent = []

    for record in history:
        try:
            record_date = datetime.strptime(record["date"], "%Y-%m-%d")
        except (ValueError, KeyError):
            continue

        if record_date >= cutoff:
            recent.append(record.get("topic", ""))

    return recent


def show_recent_topics(count=5):
    """최근 사용한 주제를 화면에 출력합니다."""
    history = load_topic_history()

    if not history:
        print("\n아직 사용된 주제가 없습니다.")
        return

    recent = history[-count:]
    print(f"\n📚 최근 사용한 주제 (최대 {count}개)")
    print("─" * 45)
    for record in reversed(recent):
        print(f"  📅 {record.get('date', '?')}  {record.get('topic', '?')}")
    print("─" * 45)
