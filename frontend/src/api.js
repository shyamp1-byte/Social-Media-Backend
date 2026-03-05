const API_BASE = import.meta.env.VITE_API_BASE ?? "http://localhost:8000";

export async function api(path, { method = "GET", body, auth = false } = {}) {
  const headers = { "Content-Type": "application/json" };
  const opts = { method, headers };

  if (body !== undefined) opts.body = JSON.stringify(body);

  opts.credentials = "include";

  const res = await fetch(`${API_BASE}${path}`, opts);

  let data = null;
  const text = await res.text();
  if (text) {
    try { data = JSON.parse(text); } catch { data = text; }
  }

  if (!res.ok) {
    const msg = (data && data.detail) ? data.detail : `HTTP ${res.status}`;
    throw new Error(msg);
  }

  return data;
}