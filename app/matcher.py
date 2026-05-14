# matcher.py - 참여자 랜덤 매칭 로직

import random
from app.history import get_recent_pairs


def create_matches(participants):
    """
    참여자를 랜덤으로 매칭합니다.

    규칙:
    - 최근 3주 내 같은 쌍은 최대한 피합니다.
    - 홀수 인원이면 마지막 팀을 3인으로 구성합니다.
    - 200번 시도 중 가장 충돌이 적은 결과를 선택합니다.
    """
    if len(participants) < 2:
        print("⚠️  매칭하려면 참여자가 2명 이상 필요합니다.")
        return []

    recent_pairs = get_recent_pairs(weeks=3)
    best_result = None
    best_conflicts = float("inf")  # 가장 적은 충돌 수 추적

    for attempt in range(200):
        # 참여자 순서를 섞습니다
        shuffled = participants[:]
        random.shuffle(shuffled)

        pairs = []

        # 홀수 인원 처리: 마지막 3명을 한 팀으로
        if len(shuffled) % 2 == 1:
            three_person_team = shuffled[-3:]
            two_person_pool = shuffled[:-3]
        else:
            two_person_pool = shuffled
            three_person_team = []

        # 2인 팀 생성
        for i in range(0, len(two_person_pool), 2):
            pairs.append([two_person_pool[i], two_person_pool[i + 1]])

        # 3인 팀 추가 (홀수 인원인 경우)
        if three_person_team:
            pairs.append(three_person_team)

        # 최근 매칭과 겹치는 쌍 수 계산
        conflicts = 0
        for pair in pairs:
            if len(pair) == 2:
                key = frozenset(pair)
                if key in recent_pairs:
                    conflicts += 1

        # 더 좋은 결과이면 저장
        if conflicts < best_conflicts:
            best_conflicts = conflicts
            best_result = pairs

        # 충돌이 0이면 완벽한 매칭, 더 이상 시도 불필요
        if conflicts == 0:
            break

    if best_conflicts > 0:
        print(f"⚠️  최근 3주 매칭과 {best_conflicts}쌍이 겹칩니다. (참여자가 적어 불가피한 경우)")

    return best_result


def format_matches(pairs):
    """매칭 결과를 보기 좋은 문자열로 만들어 반환합니다."""
    lines = []
    for pair in pairs:
        lines.append(" - ".join(pair))
    return "\n".join(lines)
