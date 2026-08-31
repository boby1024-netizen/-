import { NextResponse } from "next/server";

/**
 * 상담 신청을 받는 엔드포인트입니다.
 *
 * CONTACT_WEBHOOK_URL 환경변수가 설정되어 있으면 그쪽으로 전달하고,
 * 없으면 서버 로그에만 남깁니다. Slack Incoming Webhook, 메이크, 자피어,
 * 리센드 같은 서비스 주소를 넣으면 그대로 동작합니다.
 */

const FIELDS = ["name", "contactValue", "sector", "budget", "detail"] as const;
const MAX_LENGTH = 2000;

export async function POST(request: Request) {
  let body: unknown;

  try {
    body = await request.json();
  } catch {
    return NextResponse.json(
      { ok: false, error: "요청을 읽지 못했습니다." },
      { status: 400 },
    );
  }

  if (typeof body !== "object" || body === null) {
    return NextResponse.json(
      { ok: false, error: "요청 형식이 올바르지 않습니다." },
      { status: 400 },
    );
  }

  const record = body as Record<string, unknown>;
  const entry: Record<string, string> = {};

  for (const field of FIELDS) {
    const value = record[field];
    if (typeof value !== "string" || value.trim() === "") {
      return NextResponse.json(
        { ok: false, error: "빠진 항목이 있습니다." },
        { status: 400 },
      );
    }
    entry[field] = value.trim().slice(0, MAX_LENGTH);
  }

  const webhook = process.env.CONTACT_WEBHOOK_URL;

  if (!webhook) {
    console.info("[contact] 새 상담 신청", entry);
    return NextResponse.json({ ok: true });
  }

  try {
    const res = await fetch(webhook, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        text: [
          "새 상담 신청",
          `이름: ${entry.name}`,
          `연락처: ${entry.contactValue}`,
          `업종: ${entry.sector}`,
          `예산: ${entry.budget}`,
          `내용: ${entry.detail}`,
        ].join("\n"),
        ...entry,
      }),
    });

    if (!res.ok) {
      throw new Error(`webhook responded ${res.status}`);
    }
  } catch (error) {
    console.error("[contact] 웹훅 전달 실패", error);
    return NextResponse.json(
      { ok: false, error: "지금은 접수가 되지 않습니다." },
      { status: 502 },
    );
  }

  return NextResponse.json({ ok: true });
}
