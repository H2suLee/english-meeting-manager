# run.py - 프로그램 시작 파일
# 사용법: 터미널에서 python run.py 를 실행하세요.

import sys
import os

# 현재 폴더를 Python 경로에 추가 (import 오류 방지)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.main import run

if __name__ == "__main__":
    run()
