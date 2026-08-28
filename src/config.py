"""설정 로더: config.yaml + .env를 읽어 하나의 설정 객체로 제공."""
import os
from pathlib import Path

import yaml
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DRAFTS_DIR = PROJECT_ROOT / "output" / "drafts"
DATA_DIR = PROJECT_ROOT / "data"

load_dotenv(PROJECT_ROOT / ".env")


def load_config() -> dict:
    with open(PROJECT_ROOT / "config.yaml", encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    DRAFTS_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    return cfg


def env(key: str, required: bool = False) -> str | None:
    value = os.getenv(key) or None
    if required and not value:
        raise SystemExit(
            f"환경 변수 {key}가 설정되지 않았습니다. "
            f".env 파일을 확인하세요. (발급 방법: PLAYBOOK.md 2장)"
        )
    return value
