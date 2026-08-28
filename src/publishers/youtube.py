"""YouTube Data API v3 업로드.

최초 1회 `python -m src.main auth youtube`로 OAuth 인증 필요 (PLAYBOOK.md 2-4장).
업로드 1건 = 쿼터 1,600 (기본 일일 쿼터 10,000 → 하루 최대 6개).
"""
from pathlib import Path

from ..config import PROJECT_ROOT, env

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
TOKEN_PATH = PROJECT_ROOT / "credentials" / "token.json"


def _credentials():
    from google.auth.transport.requests import Request
    from google.oauth2.credentials import Credentials

    if not TOKEN_PATH.exists():
        raise SystemExit(
            "YouTube 인증이 필요합니다. 먼저 실행하세요:\n"
            "  python -m src.main auth youtube"
        )
    creds = Credentials.from_authorized_user_file(str(TOKEN_PATH), SCOPES)
    if creds.expired and creds.refresh_token:
        creds.refresh(Request())
        TOKEN_PATH.write_text(creds.to_json())
    return creds


def authenticate() -> None:
    """브라우저를 열어 OAuth 인증을 진행하고 토큰을 저장."""
    from google_auth_oauthlib.flow import InstalledAppFlow

    secret_file = env("YOUTUBE_CLIENT_SECRET_FILE", required=True)
    flow = InstalledAppFlow.from_client_secrets_file(secret_file, SCOPES)
    creds = flow.run_local_server(port=0)
    TOKEN_PATH.parent.mkdir(exist_ok=True)
    TOKEN_PATH.write_text(creds.to_json())
    print(f"인증 완료. 토큰 저장: {TOKEN_PATH}")


def publish(payload: dict) -> str:
    """영상을 업로드하고 video ID를 반환.

    payload에 video_path(로컬 영상 파일)가 있어야 한다.
    스크립트만 생성된 상태(1단계)라면 영상 제작 후 경로를 지정하세요.
    """
    video_path = payload.get("video_path")
    if not video_path or not Path(video_path).exists():
        raise SystemExit(
            "YouTube 업로드에는 영상 파일이 필요합니다.\n"
            "생성된 스크립트로 영상을 만든 뒤 payload에 video_path를 추가하세요.\n"
            "(TTS + FFmpeg 자동 합성은 3단계 확장 — PLAYBOOK.md 7장)"
        )

    from googleapiclient.discovery import build
    from googleapiclient.http import MediaFileUpload

    youtube = build("youtube", "v3", credentials=_credentials())
    body = {
        "snippet": {
            "title": payload["title"],
            "description": payload["description"],
            "tags": payload.get("tags", []),
            "categoryId": "27",  # Education
        },
        "status": {"privacyStatus": payload.get("privacy", "private")},
    }
    media = MediaFileUpload(video_path, chunksize=-1, resumable=True)
    request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)

    response = None
    while response is None:
        status, response = request.next_chunk()
        if status:
            print(f"  업로드 진행률: {int(status.progress() * 100)}%")
    return f"youtube_video_id={response['id']}"
