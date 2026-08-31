import { Container, LinkButton } from "@/components/ui";
import { CTA_CONTACT, nav, site } from "@/content/site";

export function Nav() {
  return (
    <header className="sticky top-0 z-50 border-b border-line bg-bg/85 backdrop-blur-md">
      <Container>
        <div className="flex h-16 items-center justify-between gap-6">
          <a
            href="#top"
            className="text-[17px] font-bold tracking-tight whitespace-nowrap"
          >
            {site.brand}
          </a>

          <nav aria-label="주요 메뉴" className="hidden lg:block">
            <ul className="flex items-center gap-8">
              {nav.map((item) => (
                <li key={item.href}>
                  <a
                    href={item.href}
                    className="text-[14px] whitespace-nowrap text-muted transition-colors duration-200 hover:text-ink"
                  >
                    {item.label}
                  </a>
                </li>
              ))}
            </ul>
          </nav>

          <LinkButton href="#contact" className="px-4 py-2 text-[14px] sm:px-5">
            {CTA_CONTACT}
          </LinkButton>
        </div>
      </Container>
    </header>
  );
}
