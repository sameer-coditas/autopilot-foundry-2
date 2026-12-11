---
name: potato
description: Potato ("Login with Coditas"), the sign-in service every Coditas internal app uses. Read before adding or changing login, logout, sessions, tokens or user identity in a Coditas app.
---

# Potato: Login with Coditas

Potato is Coditas's central OAuth 2.0 / OpenID Connect sign-in service (`https://potato.coditas.org`).
Users sign in with their `@coditas.com` Google Workspace account; other accounts are rejected.
Full pages are in `reference/` (saved from https://potato.coditas.org/docs/auth/overview, Potato v4.3.0).

## The flow (Authorization Code + PKCE)
1. **Register the app** once (`POST /auth/applications`) to get `client_id` and `client_secret`.
   Non-production: instant credentials, fake sensitive employee data, no origin checks. Production: admin approval.
2. **Login button → redirect** the browser to `GET /auth` with `response_type=code`, `client_id`, `redirect_uri`
   (must be a registered callback URL), `scope=openid profile email`, `code_challenge` (base64url SHA-256 of a
   random 43–128 char `code_verifier`), `code_challenge_method=S256`, and a random `state`. PKCE is mandatory.
3. **Callback** receives `?code=…&state=…`. Check `state` equals the one sent.
4. **Backend exchanges the code**: `POST /auth/token` (JSON) with `grant_type=authorization_code`, `code`,
   `redirect_uri`, `client_id`, `client_secret`, `code_verifier`. Returns `access_token` (RS256 JWT, 7 days),
   `id_token` (RS256 JWT with name/email/picture, 7 days), `refresh_token` (opaque, 30 days of inactivity).
5. **Use the token**: `Authorization: Bearer <access_token>`. User profile: `GET /auth/userinfo`.
6. **Refresh**: `POST /auth/token` with `grant_type=refresh_token`. The refresh token **rotates**: store the new
   one; replaying an old one is rejected.
7. **Logout**: `POST /auth/logout` with the refresh token, then clear access/ID/refresh tokens from storage.

Server-to-server calls with no user: `grant_type=client_credentials` (form-encoded); no refresh or ID token.

## Rules for code that uses Potato
- Never build a separate login: no password storage, no self-signed session JWTs, no own Google OAuth client.
- The code exchange and anything using `client_secret` run on the **server**. The secret comes from env/config,
  never from front-end code, never committed.
- Always send PKCE (`S256`) and check `state` on the callback.
- Verify tokens with the JWKS (`/.well-known/jwks.json`, `/.well-known/openid-configuration`) or by calling
  `/auth/userinfo`. Local JWKS checks do **not** see revoked tokens or deactivated users; use `/auth/userinfo`
  where that matters.
- Production server calls to Potato APIs send `X-Potato-Origin: <registered authorised URL>`.
- Tests never call the real Potato: mock `/auth`, `/auth/token` and `/auth/userinfo`.
