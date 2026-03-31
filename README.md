# Personal CFO

매일 아침 포트폴리오 현황을 텔레그램으로 받아보는 개인 자산 AI 브리핑 도구.

```
Personal CFO — 2026-03-31

📊 포트폴리오 요약: 총 $14,251 / 수익률 -2.7%
배당 현황: 평균 배당률 7.0% / 월예상배당 $83
오늘 액션 → SCHD 비중 47%(목표 20%) 이탈, 리밸런싱 검토
```

## 어떻게 동작하나요?

```
portfolio.csv  →  Codex CLI (AI 분석)  →  Telegram 알림
```

1. `portfolio.csv`에 보유 종목 입력
2. 매일 아침 AI가 수익률·배당 현황·오늘 액션을 요약
3. 텔레그램으로 전송

## 필요한 것

| 항목 | 설명 |
|------|------|
| Python 3.10+ | 기본 설치 |
| [Codex CLI](https://github.com/openai/codex) | `npm install -g @openai/codex` |
| Telegram Bot | @BotFather로 1분 만에 생성 |

> API 키 없이 **OpenAI 계정 로그인만으로** 동작합니다.

## 설치

```bash
git clone https://github.com/YOUR_USERNAME/personal-cfo
cd personal-cfo
bash setup.sh
```

`setup.sh`가 자동으로:
- Python 패키지 설치
- Codex CLI 로그인 안내
- Telegram 봇 설정
- `config/config.yaml` 생성

## 포트폴리오 입력

`config/portfolio.csv`를 열어서 본인 포트폴리오로 수정:

```csv
ticker,name,quantity,avg_price,current_price,dividend_yield
SCHD,Schwab US Dividend,100,26.50,30.48,3.4
JEPI,JPMorgan Premium,50,55.00,57.20,7.2
```

> 현재가는 직접 업데이트하거나 별도 스크립트로 연동하세요.

## 실행

```bash
# 테스트 (텔레그램 미전송)
source .venv/bin/activate
python3 main.py --dry-run

# 실전 전송
python3 main.py
```

## 매일 자동 실행

```bash
crontab -e
```

아래 줄 추가 (매일 오전 8시 30분):

```
30 8 * * * cd /path/to/personal-cfo && .venv/bin/python3 main.py >> logs/cron.log 2>&1
```

## Google Sheets 연동 (선택)

CSV 대신 Google Sheets를 데이터 소스로 쓰고 싶다면 `config/config.yaml`:

```yaml
data_source: sheets
sheets:
  spreadsheet_id: "YOUR_SPREADSHEET_ID"
  sheet_name: "Holdings"
  credentials_path: "~/.config/gws/credentials.json"
```

시트 컬럼은 자유롭게 구성할 수 있으며, `loader.py`에서 컬럼명을 맞춰주세요.

## 주의사항

- `config/config.yaml`, `config/portfolio.csv`는 `.gitignore`에 포함 (민감 정보 보호)
- AI 분석은 참고용이며 투자 조언이 아닙니다

## License

MIT
