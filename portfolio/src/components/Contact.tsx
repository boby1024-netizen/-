"use client";

import { CheckCircleIcon, WarningCircleIcon } from "@phosphor-icons/react";
import { useState, type FormEvent } from "react";

import { Reveal } from "@/components/Reveal";
import { Container, SectionTitle } from "@/components/ui";
import { contact, site } from "@/content/site";

type Status = "idle" | "sending" | "sent" | "error";

const fieldClass =
  "w-full rounded-base border border-line bg-bg px-4 py-3 text-[15px] text-ink placeholder:text-muted transition-colors duration-200 hover:border-muted focus:border-accent focus:outline-none";

function Label({ htmlFor, children }: { htmlFor: string; children: string }) {
  return (
    <label htmlFor={htmlFor} className="text-[14px] font-semibold text-ink">
      {children}
    </label>
  );
}

export function Contact() {
  const [status, setStatus] = useState<Status>("idle");
  const [message, setMessage] = useState("");

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setStatus("sending");
    setMessage("");

    const payload = Object.fromEntries(new FormData(event.currentTarget));

    try {
      const res = await fetch("/api/contact", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      const data: { ok?: boolean; error?: string } = await res.json();

      if (!res.ok || !data.ok) {
        throw new Error(data.error ?? "전송에 실패했습니다.");
      }

      setStatus("sent");
    } catch (err) {
      setStatus("error");
      setMessage(
        err instanceof Error ? err.message : "전송에 실패했습니다.",
      );
    }
  }

  if (status === "sent") {
    return (
      <section id="contact" className="border-b border-line py-20 sm:py-28">
        <Container>
          <div className="mx-auto max-w-[720px] rounded-base border border-line bg-surface px-7 py-14 text-center sm:px-10">
            <CheckCircleIcon
              size={40}
              weight="bold"
              aria-hidden
              className="mx-auto text-accent"
            />
            <h2 className="mt-5 text-[22px] font-bold sm:text-[26px]">
              접수되었습니다
            </h2>
            <p className="mx-auto mt-3 max-w-[38ch] text-[15px] leading-[1.75] text-muted">
              영업일 기준 하루 안에 {site.email} 으로 답장드리겠습니다.
            </p>
          </div>
        </Container>
      </section>
    );
  }

  const sending = status === "sending";

  return (
    <section id="contact" className="border-b border-line py-20 sm:py-28">
      <Container>
        <div className="mx-auto max-w-[720px]">
          <Reveal>
            <SectionTitle>{contact.headline}</SectionTitle>
            <p className="mt-5 text-[16px] leading-[1.8] text-muted">
              {contact.body}
            </p>
          </Reveal>

          <Reveal index={1}>
            <form onSubmit={handleSubmit} noValidate={false} className="mt-10">
              <div className="grid gap-5 sm:grid-cols-2">
                <div className="flex flex-col gap-2">
                  <Label htmlFor="name">이름</Label>
                  <input
                    id="name"
                    name="name"
                    required
                    autoComplete="name"
                    className={fieldClass}
                  />
                </div>

                <div className="flex flex-col gap-2">
                  <Label htmlFor="contactValue">연락처</Label>
                  <input
                    id="contactValue"
                    name="contactValue"
                    required
                    autoComplete="tel"
                    className={fieldClass}
                  />
                  <p className="text-[13px] text-muted">
                    전화번호나 이메일 중 편한 쪽으로 적어 주세요.
                  </p>
                </div>

                <div className="flex flex-col gap-2">
                  <Label htmlFor="sector">업종</Label>
                  <select
                    id="sector"
                    name="sector"
                    required
                    defaultValue=""
                    className={fieldClass}
                  >
                    <option value="" disabled>
                      선택해 주세요
                    </option>
                    {contact.sectors.map((option) => (
                      <option key={option} value={option}>
                        {option}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="flex flex-col gap-2">
                  <Label htmlFor="budget">예산</Label>
                  <select
                    id="budget"
                    name="budget"
                    required
                    defaultValue=""
                    className={fieldClass}
                  >
                    <option value="" disabled>
                      선택해 주세요
                    </option>
                    {contact.budgets.map((option) => (
                      <option key={option} value={option}>
                        {option}
                      </option>
                    ))}
                  </select>
                </div>

                <div className="flex flex-col gap-2 sm:col-span-2">
                  <Label htmlFor="detail">지금 겪는 문제</Label>
                  <textarea
                    id="detail"
                    name="detail"
                    rows={5}
                    required
                    className={`${fieldClass} resize-y`}
                  />
                  <p className="text-[13px] text-muted">
                    운영 중인 채널 주소가 있다면 함께 적어 주시면 도움이 됩니다.
                  </p>
                </div>
              </div>

              {status === "error" && (
                <p
                  role="alert"
                  className="mt-6 flex items-start gap-2 rounded-base border border-accent px-4 py-3 text-[14px] leading-[1.6] text-accent"
                >
                  <WarningCircleIcon
                    size={18}
                    weight="bold"
                    aria-hidden
                    className="mt-0.5 shrink-0"
                  />
                  <span>
                    {message} 계속 실패하면 {site.email} 으로 바로 보내 주세요.
                  </span>
                </p>
              )}

              <button
                type="submit"
                disabled={sending}
                className="mt-8 w-full rounded-base bg-accent px-6 py-3.5 text-[15px] font-semibold whitespace-nowrap text-on-accent transition-[background-color,transform,opacity] duration-200 hover:bg-accent-strong active:translate-y-px disabled:cursor-not-allowed disabled:opacity-60 sm:w-auto sm:px-10"
              >
                {sending ? "보내는 중" : "상담 신청 보내기"}
              </button>
            </form>
          </Reveal>
        </div>
      </Container>
    </section>
  );
}
