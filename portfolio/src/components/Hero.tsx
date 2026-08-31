import Image from "next/image";

import { Reveal } from "@/components/Reveal";
import { Container, LinkButton } from "@/components/ui";
import { CTA_CONTACT, hero } from "@/content/site";

export function Hero() {
  return (
    <section id="top" className="border-b border-line">
      <Container>
        <div className="grid items-center gap-12 pt-14 pb-16 sm:pt-20 lg:grid-cols-12 lg:gap-16 lg:pt-24 lg:pb-28">
          <div className="lg:col-span-7">
            <Reveal>
              <h1 className="text-[38px] leading-[1.12] font-bold sm:text-[52px] lg:text-[62px]">
                {hero.headline[0]}
                <br />
                {hero.headline[1]}
              </h1>
            </Reveal>

            <Reveal index={1}>
              <p className="mt-6 max-w-[46ch] text-[16px] leading-[1.75] text-muted sm:text-[18px]">
                {hero.sub}
              </p>
            </Reveal>

            <Reveal index={2}>
              <div className="mt-9 flex flex-wrap items-center gap-3">
                <LinkButton href="#contact">{CTA_CONTACT}</LinkButton>
                <LinkButton href="#work" variant="ghost">
                  작업 보기
                </LinkButton>
              </div>
            </Reveal>
          </div>

          {/* TODO: 실제 작업물 스크린샷이나 직접 촬영한 사진으로 교체하세요. */}
          <Reveal index={1} className="lg:col-span-5">
            <div className="relative aspect-[4/5] w-full overflow-hidden rounded-base bg-surface">
              <Image
                src={hero.image}
                alt={hero.imageAlt}
                fill
                priority
                sizes="(max-width: 1024px) 100vw, 40vw"
                className="object-cover"
              />
            </div>
          </Reveal>
        </div>
      </Container>
    </section>
  );
}
