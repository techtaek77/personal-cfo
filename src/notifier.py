"""텔레그램으로 브리핑 전송"""
import requests
from datetime import date


def send(token: str, chat_id: str, message: str) -> None:
    today = date.today().strftime("%Y-%m-%d")
    full_message = f"Personal CFO — {today}\n\n{message}"

    url = f"https://api.telegram.org/bot{token}/sendMessage"
    resp = requests.post(url, json={"chat_id": chat_id, "text": full_message})
    resp.raise_for_status()
