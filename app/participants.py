# participants.py - 참여자 관리 (추가, 삭제, 목록)

import os
from app.utils import get_data_path

PARTICIPANTS_FILE = get_data_path("participants.txt")


def load_participants():
    """participants.txt에서 참여자 목록을 읽어 반환합니다."""
    if not os.path.exists(PARTICIPANTS_FILE):
        return []
    with open(PARTICIPANTS_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    # 빈 줄과 앞뒤 공백 제거
    participants = [line.strip() for line in lines if line.strip()]
    return participants


def save_participants(participants):
    """참여자 목록을 participants.txt에 저장합니다."""
    with open(PARTICIPANTS_FILE, "w", encoding="utf-8") as f:
        for name in participants:
            f.write(name + "\n")


def add_participant(name):
    """새 참여자를 추가합니다."""
    name = name.strip()
    if not name:
        print("이름을 입력해주세요.")
        return

    participants = load_participants()

    if name in participants:
        print(f"'{name}'은(는) 이미 참여자 목록에 있습니다.")
        return

    participants.append(name)
    save_participants(participants)
    print(f"✅ '{name}' 추가 완료! (총 {len(participants)}명)")


def remove_participant(name):
    """참여자를 삭제합니다."""
    name = name.strip()
    if not name:
        print("이름을 입력해주세요.")
        return

    participants = load_participants()

    if name not in participants:
        print(f"'{name}'을(를) 참여자 목록에서 찾을 수 없습니다.")
        return

    participants.remove(name)
    save_participants(participants)
    print(f"🗑  '{name}' 삭제 완료! (총 {len(participants)}명)")


def list_participants():
    """참여자 목록을 화면에 출력합니다."""
    participants = load_participants()

    if not participants:
        print("\n참여자가 없습니다. 먼저 참여자를 추가해주세요. (메뉴 4번)")
        return

    print(f"\n📋 참여자 목록 (총 {len(participants)}명)")
    print("─" * 30)
    for i, name in enumerate(participants, 1):
        print(f"  {i:2}. {name}")
    print("─" * 30)
