import { Reveal } from "@/components/Reveal";
import { Container, SectionTitle } from "@/components/ui";
import { process } from "@/content/site";

export function Process() {
  return (
    <section id="process" className="border-b border-line py-20 sm:py-28">
      <Container>
        <Reveal>
          <SectionTitle>{process.headline}</SectionTitle>
        </Reveal>

        <div className="mt-12 grid gap-x-12 gap-y-10 sm:grid-cols-2 lg:gap-x-16">
          {process.steps.map((step, i) => (
            <Reveal key={step.title} index={i}>
              <div className="border-t-2 border-accent pt-5">
                <h3 className="text-[19px] font-bold">{step.title}</h3>
                <p className="mt-2.5 max-w-[42ch] text-[15px] leading-[1.8] text-muted">
                  {step.body}
                </p>
              </div>
            </Reveal>
          ))}
        </div>
      </Container>
    </section>
  );
}
