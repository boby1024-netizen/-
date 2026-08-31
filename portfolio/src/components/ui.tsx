import type { AnchorHTMLAttributes, ReactNode } from "react";

export function Container({
  children,
  className = "",
}: {
  children: ReactNode;
  className?: string;
}) {
  return (
    <div className={`mx-auto w-full max-w-[1180px] px-5 sm:px-8 ${className}`}>
      {children}
    </div>
  );
}

type LinkButtonProps = AnchorHTMLAttributes<HTMLAnchorElement> & {
  variant?: "primary" | "ghost";
  children: ReactNode;
};

/**
 * 버튼은 두 종류뿐입니다. 라벨은 한 줄을 넘기지 않는 길이로만 씁니다.
 */
export function LinkButton({
  variant = "primary",
  className = "",
  children,
  ...rest
}: LinkButtonProps) {
  const base =
    "inline-flex shrink-0 items-center justify-center whitespace-nowrap rounded-base px-6 py-3 text-[15px] font-semibold transition-[transform,background-color,border-color,color] duration-200 ease-out active:translate-y-px";

  const styles =
    variant === "primary"
      ? "bg-accent text-on-accent hover:bg-accent-strong"
      : "border border-line text-ink hover:border-ink";

  return (
    <a className={`${base} ${styles} ${className}`} {...rest}>
      {children}
    </a>
  );
}

/** 섹션 제목. 눈에 띄는 라벨 없이 제목만으로 구분합니다. */
export function SectionTitle({
  children,
  className = "",
}: {
  children: ReactNode;
  className?: string;
}) {
  return (
    <h2
      className={`text-[28px] leading-[1.25] font-bold sm:text-[38px] lg:text-[44px] ${className}`}
    >
      {children}
    </h2>
  );
}
