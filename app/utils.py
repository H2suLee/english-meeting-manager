# utils.py - 공통으로 사용하는 유틸리티 함수 모음

import os
import json
from datetime import datetime, timedelta

# 프로젝트 루트 경로 및 data 폴더 경로 계산
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")


def get_data_path(filename):
    """data 폴더 안의 파일 경로를 반환합니다."""
    return os.path.join(DATA_DIR, filename)


def load_json(filepath, default=None):
    """JSON 파일을 읽어 반환합니다. 파일이 없거나 오류가 나면 default를 반환합니다."""
    if default is None:
        default = []
    if not os.path.exists(filepath):
        return default
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        print(f"⚠️  파일을 읽는 중 오류가 발생했습니다: {filepath}")
        return default


def save_json(filepath, data):
    """데이터를 JSON 파일로 저장합니다."""
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    except IOError as e:
        print(f"⚠️  파일 저장 중 오류가 발생했습니다: {e}")


def today_str():
    """오늘 날짜를 YYYY-MM-DD 형식으로 반환합니다."""
    return datetime.today().strftime("%Y-%m-%d")


def next_meeting_date():
    """다음 월요일 날짜를 YYYY-MM-DD 형식으로 반환합니다."""
    today = datetime.today()
    # 월요일 = 0, ..., 일요일 = 6
    days_until_monday = (7 - today.weekday()) % 7
    if days_until_monday == 0:
        days_until_monday = 7  # 오늘이 월요일이면 다음 주 월요일
    next_monday = today + timedelta(days=days_until_monday)
    return next_monday.strftime("%Y-%m-%d")


def print_separator(char="─", length=45):
    """구분선을 출력합니다."""
    print(char * length)
