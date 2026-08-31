import { Container } from "@/components/ui";
import { nav, site } from "@/content/site";

export function Footer() {
  return (
    <footer className="py-14">
      <Container>
        <div className="flex flex-col gap-10 lg:flex-row lg:items-start lg:justify-between">
          <div>
            <p className="text-[17px] font-bold">{site.brand}</p>
            <p className="mt-1.5 text-[14px] text-muted">{site.tagline}</p>
            <a
              href={`mailto:${site.email}`}
              className="mt-5 inline-block text-[15px] transition-colors duration-200 hover:text-accent"
            >
              {site.email}
            </a>
          </div>

          <nav aria-label="바닥글 메뉴">
            <ul className="flex flex-wrap gap-x-7 gap-y-3">
              {nav.map((item) => (
                <li key={item.href}>
                  <a
                    href={item.href}
                    className="text-[14px] text-muted transition-colors duration-200 hover:text-ink"
                  >
                    {item.label}
                  </a>
                </li>
              ))}
            </ul>
          </nav>
        </div>

        {/* 사업자등록 후 아래 정보는 표기 의무 항목입니다. */}
        <div className="mt-12 border-t border-line pt-7 text-[13px] leading-[1.9] text-muted">
          <p>
            {site.brand} · 대표 {site.business.owner}
          </p>
          <p>사업자등록번호 {site.business.registrationNo}</p>
          <p>{site.business.address}</p>
          <p className="mt-4">
            © {new Date().getFullYear()} {site.brandEn}. All rights reserved.
          </p>
        </div>
      </Container>
    </footer>
  );
}
