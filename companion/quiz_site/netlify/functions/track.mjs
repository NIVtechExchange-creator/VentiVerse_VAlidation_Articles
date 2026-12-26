import { getStore } from "@netlify/blobs";
import { who } from "./auth.mjs";
export default async (req) => {
  if (req.method !== "POST") return new Response("POST only", { status: 405 });
  const user = who(req);
  if (!user) return new Response("Unauthorized", { status: 401 });
  let b = {};
  try { b = await req.json(); } catch {}
  const rec = { t: new Date().toISOString(), user, app: b.app === "ventiverse" ? "ventiverse" : "quiz", event: b.event === "round" ? "round" : "visit" };
  if (rec.event === "round") { rec.right = Math.max(0, Math.min(20, b.right | 0)); rec.n = Math.max(0, Math.min(20, b.n | 0)); }
  await getStore({ name: "usage", consistency: "strong" }).setJSON(`${rec.t}_${user}_${Math.random().toString(36).slice(2, 8)}`, rec);
  return Response.json({ ok: true });
};
