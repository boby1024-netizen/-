import { CheckIcon } from "@phosphor-icons/react/dist/ssr";

import { Reveal } from "@/components/Reveal";
import { Container, LinkButton, SectionTitle } from "@/components/ui";
import { CTA_CONTACT, pricing } from "@/content/site";

export function Pricing() {
  return (
    <section id="pricing" className="border-b border-line py-20 sm:py-28">
      <Container>
        <Reveal>
          <SectionTitle>{pricing.headline}</SectionTitle>
        </Reveal>

        <div className="mt-12 grid gap-5 md:grid-cols-2">
          {pricing.plans.map((plan, i) => (
            <Reveal key={plan.name} index={i}>
              <div
                className={`flex h-full flex-col rounded-base border bg-surface p-7 sm:p-9 ${
                  plan.featured ? "border-accent" : "border-line"
                }`}
              >
                <h3 className="text-[17px] font-semibold">{plan.name}</h3>

                <p className="tnum mt-4 text-[36px] leading-none font-bold sm:text-[42px]">
                  {plan.price}
                </p>
                <p className="mt-2.5 text-[14px] text-muted">
                  제작 기간 {plan.period}
                </p>

                <p className="mt-5 text-[15px] leading-[1.7] text-muted">
                  {plan.summary}
                </p>

                <ul className="mt-7 space-y-3 border-t border-line pt-7">
                  {plan.includes.map((line) => (
                    <li key={line} className="flex gap-2.5 text-[15px]">
                      <CheckIcon
                        size={18}
                        weight="bold"
                        aria-hidden
                        className="mt-0.5 shrink-0 text-accent"
                      />
                      <span className="leading-[1.6]">{line}</span>
                    </li>
                  ))}
                </ul>

                <LinkButton
                  href="#contact"
                  variant={plan.featured ? "primary" : "ghost"}
                  className="mt-9 w-full"
                >
                  {CTA_CONTACT}
                </LinkButton>
              </div>
            </Reveal>
          ))}
        </div>

        <Reveal index={2}>
          <div className="mt-5 flex flex-wrap items-baseline gap-x-5 gap-y-2 rounded-base border border-line px-7 py-6">
            <h3 className="text-[17px] font-semibold">{pricing.care.name}</h3>
            <p className="tnum text-[17px] font-bold text-accent">
              {pricing.care.price}
            </p>
            <p className="w-full text-[15px] leading-[1.7] text-muted lg:w-auto lg:flex-1">
              {pricing.care.body}
            </p>
          </div>
        </Reveal>

        <Reveal index={3}>
          <p className="mt-6 text-[14px] leading-[1.7] text-muted">
            {pricing.note}
          </p>
        </Reveal>
      </Container>
    </section>
  );
}
