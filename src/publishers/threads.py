"""Threads 공식 API 발행.

발행은 2단계: 미디어 컨테이너 생성 -> 컨테이너 발행.
토큰 발급/갱신 방법: PLAYBOOK.md 2-2장.
"""
import time

import requests

from ..config import env

API_BASE = "https://graph.threads.net/v1.0"


def publish(payload: dict) -> str:
    """텍스트 게시물을 발행하고 게시물 ID를 반환."""
    token = env("THREADS_ACCESS_TOKEN", required=True)
    user_id = env("THREADS_USER_ID", required=True)

    # 1단계: 컨테이너 생성
    r = requests.post(
        f"{API_BASE}/{user_id}/threads",
        data={"media_type": "TEXT", "text": payload["text"], "access_token": token},
        timeout=30,
    )
    r.raise_for_status()
    container_id = r.json()["id"]

    # 서버 측 처리 대기 (공식 문서 권장)
    time.sleep(3)

    # 2단계: 발행
    r = requests.post(
        f"{API_BASE}/{user_id}/threads_publish",
        data={"creation_id": container_id, "access_token": token},
        timeout=30,
    )
    r.raise_for_status()
    post_id = r.json()["id"]
    return f"threads_post_id={post_id}"


def refresh_token() -> str:
    """장기 토큰 갱신 (60일 만료 전에 실행). 새 토큰을 반환하니 .env에 교체 저장하세요."""
    token = env("THREADS_ACCESS_TOKEN", required=True)
    r = requests.get(
        f"{API_BASE}/refresh_access_token",
        params={"grant_type": "th_refresh_token", "access_token": token},
        timeout=30,
    )
    r.raise_for_status()
    new_token = r.json()["access_token"]
    print("새 토큰이 발급되었습니다. .env의 THREADS_ACCESS_TOKEN을 아래 값으로 교체하세요:\n")
    print(new_token)
    return new_token
