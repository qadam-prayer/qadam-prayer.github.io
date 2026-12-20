// Qadam vakit bildirimleri: abonelik kaydı + zamanı gelen bildirimleri gönderme
import webpush from "npm:web-push@3.6.7";
import { createClient } from "npm:@supabase/supabase-js@2";

const db = createClient(Deno.env.get("SUPABASE_URL")!, Deno.env.get("SUPABASE_SERVICE_ROLE_KEY")!);
const CORS = { "Access-Control-Allow-Origin": "*", "Access-Control-Allow-Headers": "content-type, x-cron-key", "Access-Control-Allow-Methods": "POST, OPTIONS" };
const json = (o: unknown, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { ...CORS, "Content-Type": "application/json" } });

let CFG: Record<string, string> | null = null;
async function cfg() {
  if (!CFG) { const { data } = await db.from("app_config").select("k,v"); CFG = Object.fromEntries((data || []).map((r: any) => [r.k, r.v])); }
  return CFG!;
}
const okEndpoint = (e: unknown) => typeof e === "string" && e.length < 1000 && /^https:\/\/[a-z0-9.-]+\//i.test(e);

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: CORS });
  if (req.method !== "POST") return json({ error: "method" }, 405);
  const path = new URL(req.url).pathname.split("/").pop();
  let b: any = {};
  try { b = await req.json(); } catch { /* boş gövde */ }

  if (path === "subscribe") {
    const s = b.sub;
    if (!s || !okEndpoint(s.endpoint) || !s.keys?.p256dh || !s.keys?.auth) return json({ error: "sub" }, 400);
    const jobs = Array.isArray(b.jobs) ? b.jobs.slice(0, 300) : [];
    const now = Date.now(), max = now + 16 * 864e5;
    const rows = jobs.filter((j: any) => Number.isFinite(j.t) && j.t > now && j.t < max && typeof j.b === "string")
      .map((j: any) => ({ endpoint: s.endpoint, fire_at: new Date(j.t).toISOString(), body: String(j.b).slice(0, 200) }));
    await db.from("push_subs").upsert({ endpoint: s.endpoint, p256dh: String(s.keys.p256dh).slice(0, 200), auth: String(s.keys.auth).slice(0, 100), updated_at: new Date().toISOString() });
    await db.from("push_jobs").delete().eq("endpoint", s.endpoint);
    if (rows.length) await db.from("push_jobs").insert(rows);
    return json({ ok: true, n: rows.length });
  }

  if (path === "unsubscribe") {
    if (!okEndpoint(b.endpoint)) return json({ error: "endpoint" }, 400);
    await db.from("push_subs").delete().eq("endpoint", b.endpoint);
    return json({ ok: true });
  }

  if (path === "tick") {
    const c = await cfg();
    if (req.headers.get("x-cron-key") !== c.cron_key) return json({ error: "auth" }, 401);
    webpush.setVapidDetails(c.vapid_subject, c.vapid_public, c.vapid_private);
    const now = new Date(), old = new Date(now.getTime() - 10 * 60e3);
    const { data: due } = await db.from("push_jobs").select("id,endpoint,body,fire_at,push_subs(p256dh,auth)")
      .eq("sent", false).lte("fire_at", now.toISOString()).gte("fire_at", old.toISOString()).limit(500);
    let sent = 0, gone = 0;
    for (const j of due || []) {
      const s: any = (j as any).push_subs;
      try {
        await webpush.sendNotification({ endpoint: j.endpoint, keys: { p256dh: s.p256dh, auth: s.auth } },
          JSON.stringify({ title: "Qadam", body: j.body }), { TTL: 900, urgency: "high" });
        sent++;
      } catch (e: any) {
        if (e?.statusCode === 404 || e?.statusCode === 410) { await db.from("push_subs").delete().eq("endpoint", j.endpoint); gone++; }
      }
    }
    if (due?.length) await db.from("push_jobs").update({ sent: true }).in("id", due.map((j: any) => j.id));
    await db.from("push_jobs").delete().lt("fire_at", new Date(now.getTime() - 864e5).toISOString());
    return json({ ok: true, due: due?.length || 0, sent, gone });
  }

  if (path === "key") { const c = await cfg(); return json({ key: c.vapid_public }); }
  return json({ error: "path" }, 404);
});
