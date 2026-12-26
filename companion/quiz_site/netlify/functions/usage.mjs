import { getStore } from "@netlify/blobs";
import { who } from "./auth.mjs";
export default async (req) => {
  if (who(req) !== "bill") return new Response("Forbidden", { status: 403 });
  const store = getStore({ name: "usage", consistency: "strong" });
  const { blobs } = await store.list();
  const recs = (await Promise.all(blobs.map((b) => store.get(b.key, { type: "json" })))).filter(Boolean);
  recs.sort((a, b) => (a.t < b.t ? 1 : -1));
  return Response.json(recs);
};
