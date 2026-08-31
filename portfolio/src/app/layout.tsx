import type { Metadata, Viewport } from "next";

import { site } from "@/content/site";

import "./globals.css";

export const metadata: Metadata = {
  // TODO: 도메인을 연결한 뒤 실제 주소로 바꾸세요. 오픈그래프 이미지 경로 기준이 됩니다.
  metadataBase: new URL("https://example.kr"),
  title: {
    default: `${site.brand} · 랜딩페이지 제작`,
    template: `%s · ${site.brand}`,
  },
  description:
    "필라테스 스튜디오, 병원, 학원처럼 예약과 상담이 매출인 곳을 위한 랜딩페이지를 만듭니다. 착수부터 오픈까지 2주.",
  keywords: [
    "랜딩페이지 제작",
    "홈페이지 제작",
    "필라테스 홈페이지",
    "병원 홈페이지",
    "학원 홈페이지",
  ],
  openGraph: {
    type: "website",
    locale: "ko_KR",
    siteName: site.brand,
    title: `${site.brand} · 랜딩페이지 제작`,
    description:
      "예약과 상담이 매출인 곳을 위한 랜딩페이지. 착수부터 오픈까지 2주.",
  },
  robots: { index: true, follow: true },
};

export const viewport: Viewport = {
  themeColor: [
    { media: "(prefers-color-scheme: light)", color: "#fbfbfa" },
    { media: "(prefers-color-scheme: dark)", color: "#0c0c0e" },
  ],
};

export default function RootLayout({
  children,
}: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="ko">
      <body className="antialiased">{children}</body>
    </html>
  );
}
