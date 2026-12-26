// Relays an app visit to the quiz site's usage store, forwarding the visitor's Basic-Auth login.
export default async (req) => {
  const auth = req.headers.get("authorization");
  if (!auth) return new Response("Unauthorized", { status: 401 });
  const r = await fetch("https://ventiverse-quiz.netlify.app/.netlify/functions/track", {
    method: "POST",
    headers: { authorization: auth, "content-type": "application/json" },
    body: JSON.stringify({ app: "ventiverse", event: "visit" }),
  });
  return new Response(await r.text(), { status: r.status });
};
