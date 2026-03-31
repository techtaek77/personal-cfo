#!/bin/bash
set -e

echo "================================"
echo "  Personal CFO — 초기 설정"
echo "================================"
echo ""

# 1. Python venv
echo "[1/4] Python 가상환경 설치 중..."
python3 -m venv .venv
source .venv/bin/activate
pip install -q -r requirements.txt
echo "✅ 완료"
echo ""

# 2. Codex CLI 확인
echo "[2/4] Codex CLI 확인 중..."
if ! command -v codex &> /dev/null; then
  echo "❌ Codex CLI가 없습니다. 먼저 설치해주세요:"
  echo "   npm install -g @openai/codex"
  exit 1
fi
echo "✅ Codex CLI 감지됨 ($(codex --version))"
echo ""
echo "   Codex 로그인이 필요합니다. 브라우저가 열립니다..."
codex login
echo ""

# 3. Telegram 설정
echo "[3/4] Telegram 설정"
echo ""
echo "  📌 Telegram Bot 만드는 법:"
echo "     1. Telegram에서 @BotFather 검색"
echo "     2. /newbot 입력 → 봇 이름 설정"
echo "     3. 발급된 토큰 복사"
echo ""
read -p "  Bot Token 입력: " BOT_TOKEN
echo ""
echo "  📌 Chat ID 확인하는 법:"
echo "     1. 방금 만든 봇에게 아무 메시지 전송"
echo "     2. 브라우저에서 아래 URL 열기:"
echo "     https://api.telegram.org/bot${BOT_TOKEN}/getUpdates"
echo "     3. 'chat' > 'id' 값 복사"
echo ""
read -p "  Chat ID 입력: " CHAT_ID
echo ""

# 4. 포트폴리오 CSV 설정
echo "[4/4] 포트폴리오 설정"
if [ ! -f "config/portfolio.csv" ]; then
  cp config/portfolio.csv.example config/portfolio.csv
  echo "  📄 config/portfolio.csv 파일이 생성되었습니다."
  echo "  ✏️  이 파일을 열어 본인 포트폴리오로 수정하세요."
else
  echo "  ✅ portfolio.csv 이미 존재"
fi
echo ""

# config.yaml 생성
cat > config/config.yaml << EOF
data_source: csv

csv:
  path: "config/portfolio.csv"

telegram:
  bot_token: "${BOT_TOKEN}"
  chat_id: "${CHAT_ID}"

codex:
  model: ""

schedule:
  cron: "30 8 * * *"
EOF

echo "================================"
echo "  설정 완료!"
echo "================================"
echo ""
echo "  다음 단계:"
echo "  1. config/portfolio.csv 를 본인 포트폴리오로 수정"
echo "  2. 테스트 실행: source .venv/bin/activate && python3 main.py --dry-run"
echo "  3. 텔레그램 전송: python3 main.py"
echo "  4. 매일 자동 실행 (cron 등록):"
echo "     crontab -e 로 열어서 아래 줄 추가:"
echo "     30 8 * * * cd $(pwd) && .venv/bin/python3 main.py >> logs/cron.log 2>&1"
echo ""
