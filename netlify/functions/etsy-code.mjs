// Manager-only: read (and delete) the stored Etsy OAuth code for a given state. Same token check as /api/stats.
import { getStore } from "@netlify/blobs";
import { createHash, timingSafeEqual } from "node:crypto";

// Keep in sync with TOKEN_SHA256 in stats.mjs (rotate both together).
const HASH = "ef3a8d353b78cca64b3d72589ea7452ff4a8d7e8ada8978e0e31eaf401ae679c";
const ok = (t) => !!t && !!HASH && timingSafeEqual(createHash("sha256").update(t).digest(), Buffer.from(HASH, "hex"));

export default async (req) => {
  if (!ok(req.headers.get("x-stats-token") || "")) return new Response("forbidden", { status: 403 });
  const state = new URL(req.url).searchParams.get("state") || "nostate";
  const store = getStore("etsy");
  const v = await store.get("oauth/" + state.slice(0, 64), { type: "json" });
  if (v) await store.delete("oauth/" + state.slice(0, 64));
  return Response.json(v || {});
};

export const config = { path: "/api/etsy-code" };
