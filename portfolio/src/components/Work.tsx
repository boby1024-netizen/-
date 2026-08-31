import Image from "next/image";

import { Reveal } from "@/components/Reveal";
import { Container, SectionTitle } from "@/components/ui";
import { work } from "@/content/site";

type Item = (typeof work.items)[number];

function Detail({ label, children }: { label: string; children: string }) {
  return (
    <div>
      <p className="text-[13px] font-semibold text-accent">{label}</p>
      <p className="mt-1.5 text-[15px] leading-[1.75] text-muted">{children}</p>
    </div>
  );
}

function CardBody({ item }: { item: Item }) {
  return (
    <>
      <h3 className="text-[20px] font-bold sm:text-[22px]">{item.name}</h3>
      <p className="mt-1 text-[14px] text-muted">{item.sector}</p>
      <div className="mt-5 space-y-4">
        <Detail label="과제">{item.problem}</Detail>
        <Detail label="접근">{item.approach}</Detail>
      </div>
    </>
  );
}

export function Work() {
  const [featured, ...rest] = work.items;

  return (
    <section id="work" className="border-b border-line py-20 sm:py-28">
      <Container>
        <Reveal>
          <SectionTitle>{work.headline}</SectionTitle>
          <p className="mt-5 max-w-[58ch] text-[15px] leading-[1.75] text-muted">
            {work.note}
          </p>
        </Reveal>

        {/* 세 건 그대로 세 칸. 넓은 가로형 하나에 세로형 둘을 붙여 리듬을 만듭니다. */}
        <div className="mt-12 grid gap-5 lg:grid-cols-12">
          <Reveal className="lg:col-span-12">
            <article className="grid overflow-hidden rounded-base border border-line bg-surface md:grid-cols-12">
              <div className="relative aspect-[16/10] md:col-span-5 md:aspect-auto md:min-h-[340px]">
                <Image
                  src={featured.image}
                  alt={featured.imageAlt}
                  fill
                  sizes="(max-width: 768px) 100vw, 42vw"
                  className="object-cover"
                />
              </div>
              <div className="p-7 sm:p-9 md:col-span-7 md:self-center">
                <CardBody item={featured} />
              </div>
            </article>
          </Reveal>

          {rest.map((item, i) => (
            <Reveal key={item.name} index={i} className="lg:col-span-6">
              <article className="flex h-full flex-col overflow-hidden rounded-base border border-line bg-surface">
                <div className="relative aspect-[16/10]">
                  <Image
                    src={item.image}
                    alt={item.imageAlt}
                    fill
                    sizes="(max-width: 1024px) 100vw, 46vw"
                    className="object-cover"
                  />
                </div>
                <div className="p-7 sm:p-8">
                  <CardBody item={item} />
                </div>
              </article>
            </Reveal>
          ))}
        </div>
      </Container>
    </section>
  );
}
