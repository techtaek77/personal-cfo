"""Personal CFO — 메인 실행 파일
사용법:
  python main.py              # 텔레그램 전송
  python main.py --dry-run    # 콘솔 출력만 (텔레그램 미전송)
"""
import argparse
from src.loader import load_config, load_portfolio
from src.analyzer import analyze
from src.notifier import send


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="콘솔 출력만, 텔레그램 미전송")
    parser.add_argument("--config", default="config/config.yaml", help="설정 파일 경로")
    args = parser.parse_args()

    config = load_config(args.config)
    portfolio = load_portfolio(config)
    briefing = analyze(portfolio, config["codex"]["model"])

    if args.dry_run:
        print(briefing)
        return

    tg = config["telegram"]
    send(tg["bot_token"], tg["chat_id"], briefing)
    print("전송 완료")


if __name__ == "__main__":
    main()
