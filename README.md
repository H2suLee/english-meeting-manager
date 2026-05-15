# English Meeting Manager

> 카카오톡 영어회화 오픈채팅방 운영 자동화 도구

매주 참여자 매칭, 영어 토론 주제 생성, 공지 메시지 자동 생성 및 Slack 전송까지 자동화합니다.  
Python 초보자도 바로 실행할 수 있도록 설계되었습니다.

![Python](https://img.shields.io/badge/Python-3.8+-blue)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20Mac%20%7C%20Linux-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 주요 기능

| 기능 | 설명 |
|------|------|
| 참여자 관리 | 닉네임 추가 / 삭제 / 목록 확인 |
| 랜덤 매칭 | 최근 3주 중복 회피, 홀수 인원 3인 팀 자동 처리 |
| 주제 생성 | 30개 주제 풀에서 최근 8주 중복 방지 선택 |
| 공지 생성 | 날짜 + 주제 + 매칭 결합한 메시지 자동 생성 |
| 클립보드 복사 | 생성된 공지를 바로 붙여넣기 가능하게 복사 |
| **Slack 전송** | **Incoming Webhook으로 공지 메시지 자동 전송** |
| **자동 스케줄러** | **매주 특정 요일/시간에 공지 생성 및 Slack 전송 자동 실행** |

---

## 시작하기 전에 필요한 것

1. **Python** (버전 3.8 이상)
2. **VS Code** (선택 사항, 코드를 편집할 때 사용)
3. **터미널** (명령 프롬프트 또는 PowerShell)

---

## 설치 방법 (처음 실행하는 경우 필독)

### 1단계 — Python 설치

1. 아래 주소에서 Python을 다운로드합니다.  
   **https://www.python.org/downloads/**

2. 다운로드된 설치 파일을 실행합니다.

3. **중요!** 설치 화면 맨 아래에 있는  
   **"Add Python to PATH"** 체크박스를 반드시 체크하세요.

4. "Install Now" 버튼을 클릭하여 설치를 완료합니다.

5. 설치 확인: 터미널(명령 프롬프트)을 열고 아래 명령어를 입력합니다.
   ```
   python --version
   ```
   `Python 3.x.x` 라고 출력되면 설치 성공입니다.

---

### 2단계 — VS Code 설치 (선택 사항)

코드를 편집하거나 터미널을 사용하고 싶다면 VS Code를 추천합니다.

1. **https://code.visualstudio.com/** 에서 다운로드합니다.
2. 설치 후 실행합니다.
3. VS Code 터미널 열기: 상단 메뉴 → **터미널(Terminal)** → **새 터미널(New Terminal)**

---

### 3단계 — 프로젝트 폴더 열기

**방법 A: VS Code에서 열기**

1. VS Code를 실행합니다.
2. 상단 메뉴 → **파일(File)** → **폴더 열기(Open Folder)**
3. `D:\english-meeting-manager` 폴더를 선택합니다.
4. VS Code 하단 메뉴 → **터미널** → **새 터미널**

**방법 B: 명령 프롬프트(CMD) 사용**

1. Windows 키 + R → `cmd` 입력 → 확인
2. 아래 명령어를 입력합니다.
   ```
   cd D:\english-meeting-manager
   ```

**방법 C: PowerShell 사용**

1. Windows 키 → `PowerShell` 검색 → 실행
2. 아래 명령어를 입력합니다.
   ```
   cd D:\english-meeting-manager
   ```

---

### 4단계 — 필요한 라이브러리 설치

터미널에서 아래 명령어를 실행합니다.

```
pip install -r requirements.txt
```

설치되는 라이브러리:
- **pyperclip**: 클립보드 자동 복사 기능
- **requests**: Slack Webhook HTTP 전송
- **schedule**: 자동 스케줄러 실행

---

### 5단계 — 프로그램 실행

```
python run.py
```

정상 실행되면 아래와 같은 화면이 나타납니다.

```
=============================================
     영어회화 오픈채팅방 매니저
     오늘 날짜: 2026-05-14
=============================================

아직 사용된 주제가 없습니다.

📌 메뉴를 선택하세요
--------------------------------------
  1. 매칭 생성
  2. 주제 생성
  3. 전체 공지 생성 (매칭 + 주제 + 복사)
  4. 참여자 추가
  5. 참여자 삭제
  6. 참여자 목록 보기
  7. 최근 사용 주제 보기
  0. 종료
--------------------------------------
번호 입력 (0~7):
```

---

## 처음 실행 시 순서 (단계별 가이드)

### Step 1 — 참여자 추가

프로그램을 처음 실행하면 참여자가 없습니다.  
메뉴에서 **4번**을 선택하여 참여자를 추가합니다.

```
번호 입력 (0~7): 4
추가할 참여자 이름(닉네임): Alice
✅ 'Alice' 추가 완료! (총 1명)
```

참여자가 몇 명이든 반복해서 추가할 수 있습니다.  
한글 닉네임도 지원됩니다: `홍길동`, `영어짱`, `커피러버` 등

### Step 2 — 전체 공지 생성

참여자를 모두 추가했으면 **3번**을 선택합니다.  
매칭 + 주제 + 공지 메시지가 한 번에 생성됩니다.

```
번호 입력 (0~7): 3

⏳ 매칭과 주제를 생성 중입니다...

=============================================
[이번주 영어회화 공지 ☕]

🗓 날짜:
2026-05-18

🎯 Topic:
"Do you prefer city life or countryside life?"

💬 Discussion Questions:
1. Why do people tend to prefer big cities over rural areas?
2. What are the biggest advantages of living in the countryside?
3. Could you live comfortably without public transportation?
4. What kind of neighborhood do you want to live in?
5. What place helps you feel the most relaxed?

🤝 Match
Alice - Bob
Chris - Diana

즐거운 대화 되세요 😀
=============================================

저장하고 클립보드에 복사할까요? (y/n): y
✅ 기록 저장 완료 & 클립보드에 복사되었습니다!
   카카오톡을 열고 Ctrl+V 로 붙여넣기 하세요.
```

### Step 3 — 카카오톡에 붙여넣기

카카오톡 오픈채팅방을 열고 **Ctrl + V** 를 누르면 공지 메시지가 바로 붙여넣어집니다.

---

## Slack 연동 설정

공지 메시지를 Slack 채널로 자동 전송하려면 Webhook URL을 설정해야 합니다.

### 1. Slack Incoming Webhook URL 발급

1. Slack 워크스페이스에서 **앱 관리** → **Incoming Webhooks** 검색
2. 새 Webhook 추가 후 채널 지정
3. 생성된 URL 복사 (`https://hooks.slack.com/services/...` 형태)

### 2. config.json 설정

`data/config.json` 파일을 열고 값을 채웁니다.

```json
{
  "slack_webhook_url": "https://hooks.slack.com/services/여기에-URL-입력",
  "slack_channel": "",
  "schedule_day": "monday",
  "schedule_time": "09:00"
}
```

| 항목 | 설명 | 예시 |
|------|------|------|
| `slack_webhook_url` | Slack Incoming Webhook URL | `https://hooks.slack.com/services/...` |
| `slack_channel` | 채널 지정 (비워두면 Webhook 기본 채널 사용) | `#general` |
| `schedule_day` | 자동 실행 요일 (영문 소문자) | `monday`, `friday` |
| `schedule_time` | 자동 실행 시각 (24시간제) | `09:00`, `18:30` |

> **주의**: `data/config.json` 에는 Webhook URL이 저장됩니다.  
> 이 파일을 GitHub 등 공개 저장소에 올리지 않도록 주의하세요.

---

## 자동 스케줄러 사용법

스케줄러를 사용하면 매주 정해진 요일/시간에 공지 생성과 Slack 전송이 자동으로 실행됩니다.

### 운영 모드 (실제 사용)

`data/config.json`의 `schedule_day` / `schedule_time` 설정으로 실행됩니다.

```
python run_scheduler.py
```

```
📅 운영 모드: 매주 monday 09:00 실행
   Ctrl+C 로 중지
```

- 프로그램이 실행 중인 동안 매주 지정한 시간에 자동으로 공지를 생성하고 Slack으로 전송합니다.
- **Ctrl+C** 를 누르면 스케줄러가 종료됩니다.

### 테스트 모드 (동작 확인용)

지금 바로 1회 실행 후 N분마다 반복합니다.

```
python run_scheduler.py --test 2
```

```
🔧 테스트 모드: 2분마다 실행
   지금 바로 1회 실행 후 반복합니다.
   Ctrl+C 로 중지

[2026-05-15 09:00:01] 작업 시작...
=============================================
[이번주 영어회화 공지 ☕]
...
=============================================
✅ Slack 전송 완료 & 기록 저장! (09:00:03)
```

---

## 터미널 명령어 전체 정리

```bash
# 프로젝트 폴더로 이동
cd D:\english-meeting-manager

# 라이브러리 설치 (처음 한 번만)
pip install -r requirements.txt

# 수동 실행 (대화형 메뉴)
python run.py

# 스케줄러 실행 (운영 모드)
python run_scheduler.py

# 스케줄러 테스트 (2분마다 반복)
python run_scheduler.py --test 2
```

---

## 파일 구조 설명

```
english-meeting-manager/
│
├─ run.py               ← 대화형 메뉴 시작 파일
├─ run_scheduler.py     ← 자동 스케줄러 시작 파일
│
├─ app/                 ← 핵심 기능 코드 폴더
│  ├─ main.py           ← 메뉴 화면 및 전체 흐름 제어
│  ├─ matcher.py        ← 랜덤 매칭 알고리즘
│  ├─ topics.py         ← 주제 목록 및 선택 로직
│  ├─ history.py        ← 매칭/주제 기록 저장 및 읽기
│  ├─ clipboard.py      ← 클립보드 복사 기능
│  ├─ participants.py   ← 참여자 추가/삭제/목록
│  ├─ slack_sender.py   ← Slack Incoming Webhook 전송
│  ├─ scheduler.py      ← 자동 스케줄러 (공지 생성 + Slack 전송)
│  └─ utils.py          ← 공통 유틸리티 함수
│
├─ data/                ← 데이터 저장 폴더 (자동 관리)
│  ├─ participants.txt    ← 참여자 닉네임 목록 (한 줄에 한 명)
│  ├─ match_history.json  ← 과거 매칭 기록
│  ├─ topic_history.json  ← 과거 주제 기록
│  └─ config.json         ← Slack Webhook URL 및 스케줄 설정
│
├─ requirements.txt     ← 필요한 라이브러리 목록
├─ .gitignore           ← git에서 제외할 파일 목록
└─ README.md            ← 이 파일
```

---

## 주제 추가하는 방법

`app/topics.py` 파일을 열면 `TOPIC_POOL` 이라는 목록이 있습니다.  
아래 형식을 그대로 복사해서 목록 끝에 추가하면 됩니다.

```python
{
    "topic": "여기에 메인 주제를 영어로 입력",
    "questions": [
        "질문 1을 영어로 입력",
        "질문 2를 영어로 입력",
        "질문 3을 영어로 입력",
        "질문 4를 영어로 입력",
        "질문 5를 영어로 입력"
    ]
},
```

---

## 자주 묻는 질문 (문제 해결)

### Q. `python` 명령어가 인식되지 않습니다.

A. Python 설치 시 **"Add Python to PATH"** 를 체크하지 않은 경우입니다.  
Python을 다시 설치하거나, 아래 명령어로 시도해보세요.

```
python3 run.py
```

또는 Windows의 경우:

```
py run.py
```

---

### Q. `pip install` 중 오류가 발생합니다.

A. 아래 명령어를 시도해보세요.

```
python -m pip install -r requirements.txt
```

---

### Q. 클립보드 복사가 안 됩니다.

A. Windows에서는 보통 자동으로 작동합니다.  
만약 오류가 나면 아래를 추가로 설치해보세요.

```
pip install pyperclip
```

그래도 안 된다면, 공지 텍스트를 직접 복사하여 카카오톡에 붙여넣기 하세요.

---

### Q. 한글 닉네임이 깨져 보입니다.

A. 터미널 인코딩 문제일 수 있습니다. Windows CMD에서 아래를 먼저 실행하세요.

```
chcp 65001
```

그 다음 다시 `python run.py` 를 실행하세요.

---

### Q. participants.txt 를 직접 편집해도 되나요?

A. 네, 가능합니다. 파일을 열면 한 줄에 한 명씩 닉네임이 저장되어 있습니다.  
직접 추가하거나 삭제해도 프로그램이 정상적으로 읽어옵니다.

```
Alice
Bob
Chris
Diana
홍길동
```

---

### Q. Slack 전송이 안 됩니다.

A. 아래 순서로 확인하세요.

1. `data/config.json` 에 `slack_webhook_url` 이 올바르게 입력되어 있는지 확인합니다.
2. 인터넷 연결 상태를 확인합니다.
3. Slack 워크스페이스에서 Webhook이 활성화 상태인지 확인합니다.

테스트 모드로 즉시 전송을 확인할 수 있습니다.

```
python run_scheduler.py --test 1
```

---

### Q. 스케줄러가 정해진 시간에 실행되지 않습니다.

A. `run_scheduler.py` 가 실행 중인 상태여야 합니다.  
PC를 끄거나 터미널을 닫으면 스케줄러도 멈춥니다.  
항상 켜두려면 PC 시작 시 자동 실행 설정이 필요합니다 (Windows 작업 스케줄러 등).

---

## 기술 정보

- **언어**: Python 3.8+
- **외부 라이브러리**: pyperclip (클립보드), requests (Slack HTTP 전송), schedule (스케줄러)
- **내장 라이브러리**: random, json, os, datetime
- **인코딩**: UTF-8 (한글 완전 지원)
- **플랫폼**: Windows / Mac / Linux

---

## 앞으로 추가할 수 있는 기능 아이디어

- [ ] 주차별 출석 체크 기능
- [ ] 엑셀 파일로 매칭 결과 내보내기
- [x] 자동 공지 전송 (Slack Webhook 연동)
- [ ] 웹 UI 버전 (Flask/Streamlit)
- [ ] 참여자별 매칭 횟수 통계

---

문의 또는 기능 추가 요청은 Claude Code 채팅창에서 언제든지 요청하세요.
