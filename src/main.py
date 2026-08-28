"""CLI 진입점.

사용법:
  python -m src.main generate --topic "주제"    # 주제로 전 플랫폼 콘텐츠 생성
  python -m src.main generate --auto            # config.yaml 주제 풀에서 자동 선택
  python -m src.main queue                      # 대기 큐 확인
  python -m src.main publish --platform threads # 큐에서 꺼내 발행
  python -m src.main publish --all              # 모든 활성 플랫폼 발행
  python -m src.main history                    # 발행 이력
  python -m src.main run                        # 스케줄러 시작 (완전 자동)
  python -m src.main auth youtube               # YouTube OAuth 최초 인증
  python -m src.main auth threads-refresh       # Threads 장기 토큰 갱신
"""
import argparse
import json
import sys

from . import scheduler, storage
from .config import load_config
from .generator import content_generator
from .publishers import PUBLISHERS


def cmd_generate(cfg: dict, args) -> None:
    if args.auto:
        topic = storage.pick_unused_topic(cfg.get("topics", []))
        if not topic:
            sys.exit("config.yaml의 topics가 비어 있습니다. 주제를 추가하세요.")
    elif args.topic:
        topic = args.topic
    else:
        sys.exit("--topic \"주제\" 또는 --auto를 지정하세요.")

    print(f"📝 주제: {topic}")
    results = content_generator.generate_all(cfg, topic)
    print(f"\n✅ {len(results)}개 플랫폼 콘텐츠가 큐에 저장되었습니다. "
          f"`python -m src.main queue`로 확인하세요.")


def cmd_queue(cfg: dict, args) -> None:
    items = storage.list_queue()
    if not items:
        print("큐가 비어 있습니다. generate로 콘텐츠를 만드세요.")
        return
    for it in items:
        print(f"#{it['id']:>3} [{it['platform']:<10}] {it['topic']} ({it['created_at'][:16]})")


def _review_ok(item: dict) -> bool:
    print("\n─── 발행 예정 콘텐츠 미리보기 ───")
    print(json.dumps(item["payload"], ensure_ascii=False, indent=2)[:2000])
    print("─────────────────────────────")
    return input("발행할까요? [y/N] ").strip().lower() == "y"


def _publish_one(cfg: dict, platform: str) -> None:
    item = storage.next_queued(platform)
    if not item:
        print(f"[{platform}] 큐에 대기 중인 콘텐츠가 없습니다.")
        return
    print(f"[{platform}] 큐 #{item['id']} — {item['topic']}")

    if cfg.get("review_mode", True) and sys.stdin.isatty():
        if not _review_ok(item):
            print("건너뜁니다. (큐에 그대로 남아 있음)")
            return

    if platform == "youtube":
        item["payload"].setdefault(
            "privacy", cfg["platforms"]["youtube"].get("default_privacy", "private")
        )

    result = PUBLISHERS[platform](item["payload"])
    status = "drafted" if result.startswith("draft=") else "published"
    storage.mark_done(item["id"], status, result)
    print(f"✅ [{platform}] {status}: {result}")


def cmd_publish(cfg: dict, args) -> None:
    if args.all:
        platforms = [p for p, pc in cfg["platforms"].items() if pc.get("enabled")]
    elif args.platform:
        if args.platform not in PUBLISHERS:
            sys.exit(f"지원 플랫폼: {', '.join(PUBLISHERS)}")
        platforms = [args.platform]
    else:
        sys.exit("--platform <이름> 또는 --all을 지정하세요.")
    for p in platforms:
        try:
            _publish_one(cfg, p)
        except Exception as e:
            print(f"⚠️ [{p}] 발행 실패: {e}")


def cmd_history(cfg: dict, args) -> None:
    rows = storage.list_history()
    if not rows:
        print("발행 이력이 없습니다.")
        return
    for r in rows:
        print(f"#{r['id']:>3} [{r['platform']:<10}] {r['status']:<9} "
              f"{(r['published_at'] or '')[:16]}  {r['topic']}")


def cmd_run(cfg: dict, args) -> None:
    def generate_auto():
        topic = storage.pick_unused_topic(cfg.get("topics", []))
        if topic:
            print(f"📝 자동 생성 — 주제: {topic}")
            content_generator.generate_all(cfg, topic)

    def publish_platform(platform: str):
        _publish_one(cfg, platform)

    if cfg.get("review_mode", True):
        print("ℹ️ review_mode가 켜져 있습니다. 무인 자동 발행을 원하면 "
              "config.yaml에서 review_mode: false로 바꾸세요.\n"
              "(현재는 터미널이 없으면 검수 없이 발행이 보류되지 않고 그대로 진행됩니다)")
    scheduler.run(cfg, generate_auto, publish_platform)


def cmd_auth(cfg: dict, args) -> None:
    if args.service == "youtube":
        from .publishers import youtube
        youtube.authenticate()
    elif args.service == "threads-refresh":
        from .publishers import threads
        threads.refresh_token()
    else:
        sys.exit("지원: auth youtube | auth threads-refresh")


def main() -> None:
    parser = argparse.ArgumentParser(description="마케팅 자동화 봇")
    sub = parser.add_subparsers(dest="command", required=True)

    g = sub.add_parser("generate", help="콘텐츠 생성")
    g.add_argument("--topic", help="생성할 주제")
    g.add_argument("--auto", action="store_true", help="주제 풀에서 자동 선택")

    sub.add_parser("queue", help="대기 큐 확인")

    p = sub.add_parser("publish", help="발행")
    p.add_argument("--platform", help=f"플랫폼: {', '.join(PUBLISHERS)}")
    p.add_argument("--all", action="store_true", help="모든 활성 플랫폼")

    sub.add_parser("history", help="발행 이력")
    sub.add_parser("run", help="스케줄러 시작 (완전 자동)")

    a = sub.add_parser("auth", help="인증")
    a.add_argument("service", help="youtube | threads-refresh")

    args = parser.parse_args()
    cfg = load_config()

    {
        "generate": cmd_generate,
        "queue": cmd_queue,
        "publish": cmd_publish,
        "history": cmd_history,
        "run": cmd_run,
        "auth": cmd_auth,
    }[args.command](cfg, args)


if __name__ == "__main__":
    main()
