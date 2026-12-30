# Backend Architecture, SaaS Multi-Tenancy & Security Gates

## 1. Clean Backend Architecture (Tier B & Tier C)
- **Layered Separation:** Separate HTTP routing/controllers, business services, and DB repositories. Never place raw SQL or business mutations inside UI components.
- **Server-Side Schema Validation:** Validate 100% of request bodies, query params, and headers on the server (Zod / Pydantic).
- **Safe Error Responses:** Return structured JSON errors (`{ "error": { "code": "...", "message": "..." } }`) without stack traces or internal SQL details.

## 2. BaaS Security Gates (Supabase & Firebase)
- **Supabase:**
  - Enable RLS on every table. **Strictly forbid** permissive policies like `USING (true)` or `WITH CHECK (true)` on tenant/user data.
  - Include explicit `WITH CHECK` clauses on `INSERT`/`UPDATE` policies and index policy columns (`tenant_id`, `user_id`).
  - Never expose `SUPABASE_SERVICE_ROLE_KEY` to client bundles (remember `service_role` bypasses RLS completely).
  - Apply strict RLS policies to `storage.objects` buckets, set `security_invoker = true` on views, and pin `SET search_path = public` on any `SECURITY DEFINER` function.
- **Firebase:**
  - Enforce `request.auth != null` AND explicit ownership/`request.auth.token.tenantId` checks in `firestore.rules` and `storage.rules` (scope storage paths per tenant/user).

## 3. SaaS Multi-Tenancy, BOLA & Billing Gates (Tier C)
- **Server-Derived Tenant Context:** Derive `tenant_id` **exclusively from the verified server session/JWT**. **Never** trust `tenant_id` sent in client request bodies, query strings, or custom headers.
- **Object-Level Authorization (BOLA):** Verify resource ownership (`WHERE id = :id AND tenant_id = :sessionTenantId`) on every `GET`, `PATCH`, and `DELETE` endpoint.
- **Webhook Security:** Verify payment gateway signatures (Stripe, Midtrans, Xendit) against the **unparsed raw request body**, enforce timestamp tolerance (anti-replay), and store processed event IDs for idempotency.
- **Entitlement Enforcement:** Verify active subscription/plan limits server-side before allowing gated SaaS actions.

## 4. Mandatory Security Checklist
- **XSS:** Context-aware output escaping; zero un-sanitized `innerHTML` / `dangerouslySetInnerHTML` / `v-html`.
- **CORS:** Explicit origin allowlist configured (never `Access-Control-Allow-Origin: *` with `credentials: true`).
- **File Uploads:** Enforce size limits, validate file **magic bytes** (not just MIME header), **block SVG uploads** from same-origin serving, and generate server-side filenames.
- **Auth & Rate Limiting:** `HttpOnly; Secure; SameSite=Lax` cookies, session invalidation on password reset, and rate limiting on auth + public form endpoints.
- **Headers & Logs:** Enforce HSTS, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, CSP (with hashes/nonces for inline scripts), and redact tokens/PII from logs.
