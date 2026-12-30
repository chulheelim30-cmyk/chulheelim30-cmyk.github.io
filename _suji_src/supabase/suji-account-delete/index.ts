// SuziQ 회원 탈퇴: 로그인한 본인 것만 즉시 삭제(저장 사업지·이용 정보·계정).
// 풍년 커뮤니티가 같은 로그인 계정을 쓰고 있으면(pung_social) 로그인 계정은 남기고 SuziQ 자료만 지운다(2026-12-30)
import { createClient } from "npm:@supabase/supabase-js@2.49.4";

const ORIGINS = ["https://suji.pungnyeon.kr", "https://chulheelim30-cmyk.github.io", "capacitor://localhost", "https://localhost", "http://localhost"];
const cors = (o: string | null) => ({
  "Access-Control-Allow-Origin": o && ORIGINS.includes(o) ? o : ORIGINS[0],
  "Access-Control-Allow-Headers": "authorization, apikey, content-type",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Vary": "Origin",
});

Deno.serve(async (req) => {
  const h = cors(req.headers.get("origin"));
  if (req.method === "OPTIONS") return new Response(null, { headers: h });
  if (req.method !== "POST") return new Response(JSON.stringify({ ok: false, error: "POST only" }), { status: 405, headers: { ...h, "Content-Type": "application/json" } });
  const token = (req.headers.get("authorization") || "").replace(/^Bearer\s+/i, "");
  const admin = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
  const { data, error } = await admin.auth.getUser(token);
  if (error || !data?.user) return new Response(JSON.stringify({ ok: false, error: "로그인이 필요합니다" }), { status: 401, headers: { ...h, "Content-Type": "application/json" } });
  const uid = data.user.id;
  const fail = () => new Response(JSON.stringify({ ok: false, error: "삭제하지 못했습니다. 잠시 후 다시 시도해 주세요" }), { status: 500, headers: { ...h, "Content-Type": "application/json" } });
  const { data: shared, error: shErr } = await admin.from("pung_social").select("auth_uid").eq("auth_uid", uid).limit(1);
  if (shErr) return fail();
  const { error: e1 } = await admin.from("suji_sites").delete().eq("user_id", uid);
  if (e1) return fail();
  if (shared && shared.length) {
    const { error: e2 } = await admin.from("suji_profiles").delete().eq("id", uid);
    if (e2) return fail();
    return new Response(JSON.stringify({ ok: true, shared: true }), { headers: { ...h, "Content-Type": "application/json" } });
  }
  const { error: delErr } = await admin.auth.admin.deleteUser(uid);
  if (delErr) return fail();
  return new Response(JSON.stringify({ ok: true }), { headers: { ...h, "Content-Type": "application/json" } });
});
