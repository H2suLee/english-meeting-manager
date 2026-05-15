# slack_sender.py - Slack Incoming Webhook으로 메시지 전송

import requests
from app.utils import get_data_path, load_json

CONFIG_FILE = get_data_path("config.json")


def get_webhook_url():
    """config.json에서 Slack webhook URL을 읽어옵니다."""
    config = load_json(CONFIG_FILE, default={})
    return config.get("slack_webhook_url", "")


def send_to_slack(text):
    """
    Slack으로 메시지를 전송합니다.
    성공하면 True, 실패하면 False를 반환합니다.
    """
    url = get_webhook_url()

    if not url:
        print("❌ Slack webhook URL이 설정되지 않았습니다.")
        print("   data/config.json 에서 slack_webhook_url 을 설정해주세요.")
        return False

    try:
        response = requests.post(url, json={"text": text}, timeout=10)
        if response.status_code == 200:
            return True
        else:
            print(f"❌ Slack 전송 실패: HTTP {response.status_code} / {response.text}")
            return False
    except requests.exceptions.ConnectionError:
        print("❌ 인터넷 연결을 확인해주세요.")
        return False
    except requests.exceptions.Timeout:
        print("❌ Slack 서버 응답 시간 초과.")
        return False
    except Exception as e:
        print(f"❌ Slack 전송 중 오류: {e}")
        return False
