# clipboard.py - 클립보드 복사 기능

try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False


def copy_to_clipboard(text):
    """
    텍스트를 클립보드에 복사합니다.
    성공하면 True, 실패하면 False를 반환합니다.
    """
    if not CLIPBOARD_AVAILABLE:
        print("⚠️  pyperclip이 설치되지 않아 클립보드 복사를 건너뜁니다.")
        print("   터미널에서 다음 명령어를 실행해주세요: pip install pyperclip")
        return False

    try:
        pyperclip.copy(text)
        return True
    except Exception as e:
        print(f"⚠️  클립보드 복사 중 오류가 발생했습니다: {e}")
        return False
