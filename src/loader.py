"""데이터 로더 — config.yaml의 data_source에 따라 sheets 또는 csv로 분기"""
import csv
import yaml
from pathlib import Path


def load_config(config_path: str = "config/config.yaml") -> dict:
    with open(config_path) as f:
        return yaml.safe_load(f)


def load_portfolio(config: dict) -> list[dict]:
    source = config.get("data_source", "csv")
    if source == "sheets":
        return _load_from_sheets(config["sheets"])
    return _load_from_csv(config["csv"]["path"])


def _load_from_csv(path: str) -> list[dict]:
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _load_from_sheets(cfg: dict) -> list[dict]:
    import json
    import gspread
    from google.oauth2.credentials import Credentials
    from google.auth.transport.requests import Request
    from pathlib import Path

    creds_path = Path(cfg["credentials_path"]).expanduser()
    info = json.loads(creds_path.read_text())

    creds = Credentials(
        token=None,
        refresh_token=info["refresh_token"],
        client_id=info["client_id"],
        client_secret=info["client_secret"],
        token_uri="https://oauth2.googleapis.com/token",
    )
    creds.refresh(Request())

    gc = gspread.authorize(creds)
    ws = gc.open_by_key(cfg["spreadsheet_id"]).worksheet(cfg["sheet_name"])
    rows = ws.get_all_records()
    return rows
