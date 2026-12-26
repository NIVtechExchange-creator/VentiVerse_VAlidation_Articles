// VV_AUTH holds the space-separated user:password list from the site's Basic-Auth rule.
export function who(req) {
  const h = req.headers.get("authorization") || "";
  if (!h.startsWith("Basic ")) return null;
  let pair;
  try { pair = atob(h.slice(6)); } catch { return null; }
  const ok = (process.env.VV_AUTH || "").split(/\s+/).filter(Boolean);
  return ok.includes(pair) ? pair.split(":")[0].toLowerCase() : null;
}
