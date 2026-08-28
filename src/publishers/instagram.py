"""Instagram Graph API 발행.

전제: 프로페셔널 계정 + Facebook 페이지 연결 (PLAYBOOK.md 2-3장).
이미지가 공개 URL에 있어야 하므로 Cloudinary 업로드를 지원한다.
"""
import time

import requests

from ..config import env

API_BASE = "https://graph.facebook.com/v21.0"


def _upload_to_cloudinary(image_path: str) -> str:
    """로컬 이미지를 Cloudinary에 올려 공개 URL을 얻는다."""
    import cloudinary
    import cloudinary.uploader

    cloudinary.config(
        cloud_name=env("CLOUDINARY_CLOUD_NAME", required=True),
        api_key=env("CLOUDINARY_API_KEY", required=True),
        api_secret=env("CLOUDINARY_API_SECRET", required=True),
    )
    result = cloudinary.uploader.upload(image_path)
    return result["secure_url"]


def publish(payload: dict) -> str:
    """이미지 1장 + 캡션 게시물을 발행하고 게시물 ID를 반환.

    payload에 image_url(공개 URL) 또는 image_path(로컬 파일) 중 하나가 있어야 한다.
    없으면 캡션만 준비된 상태이므로 안내 후 중단.
    """
    token = env("INSTAGRAM_ACCESS_TOKEN", required=True)
    ig_user = env("INSTAGRAM_BUSINESS_ACCOUNT_ID", required=True)

    image_url = payload.get("image_url")
    if not image_url and payload.get("image_path"):
        image_url = _upload_to_cloudinary(payload["image_path"])
    if not image_url:
        raise SystemExit(
            "Instagram 발행에는 이미지가 필요합니다.\n"
            "payload에 image_url(공개 URL) 또는 image_path(로컬 파일)를 추가하세요.\n"
            "카드뉴스 자동 생성(2단계 확장)은 PLAYBOOK.md 7장 참고."
        )

    caption = payload["caption"]
    if payload.get("hashtags"):
        caption += "\n\n" + " ".join(f"#{t.lstrip('#')}" for t in payload["hashtags"])

    # 1단계: 미디어 컨테이너 생성
    r = requests.post(
        f"{API_BASE}/{ig_user}/media",
        data={"image_url": image_url, "caption": caption, "access_token": token},
        timeout=60,
    )
    r.raise_for_status()
    container_id = r.json()["id"]

    time.sleep(5)  # 미디어 처리 대기

    # 2단계: 발행
    r = requests.post(
        f"{API_BASE}/{ig_user}/media_publish",
        data={"creation_id": container_id, "access_token": token},
        timeout=60,
    )
    r.raise_for_status()
    return f"instagram_post_id={r.json()['id']}"
