# run_scheduler.py - 스케줄러 시작 파일
#
# 사용법:
#   python run_scheduler.py           → 운영 모드 (config.json 요일/시간으로 실행)
#   python run_scheduler.py --test 2  → 테스트 모드 (2분마다 실행)

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.scheduler import run_scheduler

if __name__ == "__main__":
    if "--test" in sys.argv:
        try:
            idx = sys.argv.index("--test")
            minutes = int(sys.argv[idx + 1]) if idx + 1 < len(sys.argv) else 1
        except (ValueError, IndexError):
            minutes = 1
        run_scheduler(interval_minutes=minutes)
    else:
        run_scheduler()
