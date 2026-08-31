import { CaretDownIcon } from "@phosphor-icons/react/dist/ssr";

import { Reveal } from "@/components/Reveal";
import { Container, SectionTitle } from "@/components/ui";
import { faq } from "@/content/site";

export function Faq() {
  return (
    <section id="faq" className="border-b border-line py-20 sm:py-28">
      <Container>
        <div className="lg:max-w-[820px]">
          <Reveal>
            <SectionTitle>{faq.headline}</SectionTitle>
          </Reveal>

          <div className="mt-10 border-t border-line">
            {faq.items.map((item, i) => (
              <Reveal key={item.q} index={i}>
                <details className="group border-b border-line">
                  <summary className="flex cursor-pointer list-none items-center justify-between gap-6 py-5 text-[16px] font-semibold sm:text-[17px] [&::-webkit-details-marker]:hidden">
                    {item.q}
                    <CaretDownIcon
                      size={18}
                      weight="bold"
                      aria-hidden
                      className="shrink-0 text-muted transition-transform duration-200 group-open:rotate-180"
                    />
                  </summary>
                  <p className="max-w-[62ch] pb-6 text-[15px] leading-[1.8] text-muted">
                    {item.a}
                  </p>
                </details>
              </Reveal>
            ))}
          </div>
        </div>
      </Container>
    </section>
  );
}
