// Etsy OAuth callback: stores the one-time authorization code privately (Netlify Blobs) so the manager can exchange it.
// The code is useless without the PKCE verifier, which never leaves the manager's session.
import { getStore } from "@netlify/blobs";

export default async (req) => {
  const u = new URL(req.url);
  const code = u.searchParams.get("code") || "";
  const state = u.searchParams.get("state") || "";
  const error = u.searchParams.get("error") || "";
  if (code || error) {
    await getStore("etsy").setJSON("oauth/" + (state || "nostate").slice(0, 64), { code: code.slice(0, 512), error: error.slice(0, 200), at: new Date().toISOString() });
  }
  const ok = code && !error;
  const html = `<!doctype html><html lang="he" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">
<title>Etsy – ${ok ? "החיבור הצליח" : "החיבור לא הושלם"}</title>
<body style="font-family:system-ui,sans-serif;max-width:560px;margin:15vh auto;padding:0 16px;text-align:center">
<h1>${ok ? "✓ החיבור ל-Etsy הצליח" : "החיבור ל-Etsy לא הושלם"}</h1>
<p>${ok ? "אפשר לסגור את הדף ולחזור לשיחה עם Claude." : "אפשר לסגור את הדף ולספר ל-Claude מה קרה."}</p></body></html>`;
  return new Response(html, { headers: { "content-type": "text/html; charset=utf-8", "cache-control": "no-store" } });
};

export const config = { path: "/etsy/callback/" };
