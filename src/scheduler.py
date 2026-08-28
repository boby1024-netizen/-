"""자동 실행 스케줄러.

config.yaml의 schedule 설정(cron 형식)대로 콘텐츠 생성/발행을 반복 실행한다.
봇 티 방지를 위해 각 작업에 0~random_delay_minutes분의 랜덤 지연을 준다.

서버/NAS/라즈베리파이에서 `python -m src.main run`으로 상시 구동.
"""
import random
import time

from apscheduler.schedulers.blocking import BlockingScheduler
from apscheduler.triggers.cron import CronTrigger


def _delayed(func, max_delay_min: int):
    def wrapper():
        delay = random.randint(0, max_delay_min * 60)
        if delay:
            print(f"랜덤 지연 {delay // 60}분 {delay % 60}초 후 실행...")
            time.sleep(delay)
        try:
            func()
        except Exception as e:  # 한 작업 실패가 스케줄러 전체를 죽이지 않게
            print(f"⚠️ 작업 실패: {e}")
    return wrapper


def run(cfg: dict, generate_fn, publish_fn) -> None:
    """generate_fn(): 자동 주제 선택+생성 / publish_fn(platform): 해당 플랫폼 발행."""
    sched = BlockingScheduler(timezone="Asia/Seoul")
    delay = cfg["schedule"].get("random_delay_minutes", 0)

    sched.add_job(
        _delayed(generate_fn, delay),
        CronTrigger.from_crontab(cfg["schedule"]["generate"]),
        name="generate",
    )
    for platform, cron in cfg["schedule"]["publish"].items():
        if not cfg["platforms"].get(platform, {}).get("enabled", False):
            continue
        sched.add_job(
            _delayed(lambda p=platform: publish_fn(p), delay),
            CronTrigger.from_crontab(cron),
            name=f"publish:{platform}",
        )

    print("🤖 스케줄러 시작 (Ctrl+C로 종료)")
    for job in sched.get_jobs():
        print(f"  - {job.name}: {job.trigger}")
    sched.start()
