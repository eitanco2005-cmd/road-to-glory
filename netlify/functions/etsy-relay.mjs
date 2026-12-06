// Manager-only relay to Etsy Open API v3 (owner-approved 2026-12-05). The cloud session's proxy strips Authorization
// headers for api.etsy.com, so calls go: manager -> this function -> api.etsy.com.
// - Etsy app key lives ONLY in the Netlify env var ETSY_API_KEY ("keystring:sharedsecret").
// - The OAuth access token is sent per request in X-Etsy-Token (never stored here).
// - Access requires X-Stats-Token whose SHA-256 matches HASH (rotate together with stats.mjs and etsy-code.mjs).
import { createHash, timingSafeEqual } from "node:crypto";

const HASH = "f4991b797eb6084e640fed489e6351ed76dab6b695e719aa49eae30bb6d7574b";
const ok = (t) => !!t && timingSafeEqual(createHash("sha256").update(t).digest(), Buffer.from(HASH, "hex"));

export default async (req) => {
  if (!ok(req.headers.get("x-stats-token") || "")) return new Response("forbidden", { status: 403 });
  const key = process.env.ETSY_API_KEY || "";
  if (!key) return Response.json({ error: "ETSY_API_KEY not set in Netlify" }, { status: 500 });
  const u = new URL(req.url);
  const path = u.searchParams.get("path") || "";
  if (!/^\/v3\/(application|public)\/[A-Za-z0-9_\/\-]+$/.test(path)) return Response.json({ error: "bad path" }, { status: 400 });
  u.searchParams.delete("path");
  const target = "https://api.etsy.com" + path + (u.searchParams.toString() ? "?" + u.searchParams.toString() : "");
  const headers = { "x-api-key": key };
  const tok = req.headers.get("x-etsy-token"); if (tok) headers["authorization"] = "Bearer " + tok;
  const ct = req.headers.get("content-type"); if (ct) headers["content-type"] = ct;
  const init = { method: req.method, headers };
  if (!["GET", "HEAD"].includes(req.method)) init.body = Buffer.from(await req.arrayBuffer());
  const r = await fetch(target, init);
  const nobody = [101, 204, 205, 304].includes(r.status);
  return new Response(nobody ? null : await r.arrayBuffer(), { status: r.status, headers: { "content-type": r.headers.get("content-type") || "application/json", "cache-control": "no-store" } });
};

export const config = { path: "/api/etsy" };
