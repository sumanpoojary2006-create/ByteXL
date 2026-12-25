import { timingSafeEqual } from "node:crypto";

const BYTEXL_ORIGIN = "https://app.bytexl.ai";

function tokenMatches(received, expected) {
  if (!received || !expected) return false;
  const left = Buffer.from(received);
  const right = Buffer.from(expected);
  return left.length === right.length && timingSafeEqual(left, right);
}

export default async function handler(request, response) {
  const authorization = String(request.headers.authorization || "");
  const receivedToken = authorization.replace(/^Bearer\s+/i, "");
  const acceptedTokens = [
    process.env.BYTEXL_CONTENT_TOKEN,
    process.env.BYTEXL_UPLOAD_TOKEN,
  ].filter(Boolean);

  if (!acceptedTokens.some((token) => tokenMatches(receivedToken, token))) {
    return response.status(401).json({ detail: "Unauthorized" });
  }

  const pathParts = String(request.query.path || "").split("/").filter(Boolean);
  if (!pathParts.length || pathParts.some((part) => part === "." || part === "..")) {
    return response.status(400).json({ detail: "Invalid ByteXL path" });
  }

  const target = new URL(`/${pathParts.map(encodeURIComponent).join("/")}`, BYTEXL_ORIGIN);
  for (const [key, value] of Object.entries(request.query)) {
    if (key === "path") continue;
    for (const item of Array.isArray(value) ? value : [value]) {
      if (item != null) target.searchParams.append(key, String(item));
    }
  }

  const method = String(request.method || "GET").toUpperCase();
  const headers = {
    Authorization: `Bearer ${receivedToken}`,
    Accept: "application/json",
  };
  const readOnly = method === "GET" || method === "HEAD";
  const attempts = readOnly ? 3 : 1;
  const deadline = Date.now() + 45000;
  const retryableStatuses = new Set([502, 503, 504]);
  let lastError;

  for (let attempt = 0; attempt < attempts; attempt++) {
    const remaining = deadline - Date.now();
    if (remaining <= 0) break;
    const options = {
      method,
      headers,
      signal: AbortSignal.timeout(readOnly ? Math.min(14000, remaining) : remaining),
    };
    if (!readOnly) {
      headers["Content-Type"] = "application/json";
      options.body = JSON.stringify(request.body ?? {});
    }

    try {
      const upstream = await fetch(target, options);
      if (readOnly && retryableStatuses.has(upstream.status) && attempt < attempts - 1) {
        await upstream.body?.cancel();
        await new Promise(resolve => setTimeout(resolve, 250 * (attempt + 1)));
        continue;
      }
      const body = await upstream.arrayBuffer();
      response.status(upstream.status);
      response.setHeader(
        "Content-Type",
        upstream.headers.get("content-type") || "application/json; charset=utf-8",
      );
      response.setHeader("Cache-Control", "private, no-store");
      return response.send(Buffer.from(body));
    } catch (error) {
      lastError = error;
      if (attempt < attempts - 1) {
        await new Promise(resolve => setTimeout(resolve, 250 * (attempt + 1)));
      }
    }
  }

  const timedOut = lastError && (lastError.name === "TimeoutError" || lastError.name === "AbortError");
  return response.status(502).json({
    detail: timedOut ? "ByteXL request timed out after read retries" : "ByteXL request failed",
  });
}
