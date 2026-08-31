import { Reveal } from "@/components/Reveal";
import { Container, SectionTitle } from "@/components/ui";
import { stance } from "@/content/site";

export function Stance() {
  return (
    <section className="border-b border-line py-20 sm:py-28">
      <Container>
        <Reveal>
          <SectionTitle className="max-w-[18ch]">{stance.headline}</SectionTitle>
        </Reveal>

        <Reveal index={1}>
          <p className="mt-7 max-w-[62ch] text-[16px] leading-[1.85] text-muted sm:text-[18px]">
            {stance.body}
          </p>
        </Reveal>

        <dl className="mt-14 grid gap-px overflow-hidden rounded-base bg-line sm:grid-cols-3">
          {stance.facts.map((fact, i) => (
            <Reveal key={fact.label} index={i} className="bg-bg">
              <div className="px-6 py-8 sm:px-7">
                <dt className="tnum text-[34px] leading-none font-bold text-accent sm:text-[40px]">
                  {fact.value}
                </dt>
                <dd className="mt-3 text-[14px] leading-[1.6] text-muted">
                  {fact.label}
                </dd>
              </div>
            </Reveal>
          ))}
        </dl>
      </Container>
    </section>
  );
}
