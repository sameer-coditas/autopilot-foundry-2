<!-- Source: https://potato.coditas.org/docs/auth/quick-start (Potato v4.3.0), saved 2026-12-11 -->

# Quick Start Guide

Add "Login with Coditas" to your app and access the Employee Data API in 3 steps. You'll need the Client ID and Client Secret you received when registering your app on Potato.

Prerequisites
If you haven't registered your app yet, see Register Application first.
## Step 1 — Redirect user to Potato

When a user clicks "Login with Coditas" in your app, redirect them to Potato's authorization endpoint. Potato handles the Google SSO flow and redirects back to your callback URL with an authorization code.

```
// 1. Generate PKCE values
const codeVerifier = generateRandomString(43);
const codeChallenge = base64url(sha256(codeVerifier));
const state = generateRandomString(16);

// 2. Redirect the user to Potato
const authUrl = "https://potato.coditas.org/auth?" + new URLSearchParams({
  response_type: "code",
  client_id:     "<YOUR_CLIENT_ID>",
  redirect_uri:  "https://yourapp.com/callback",
  scope:         "openid profile email",
  code_challenge: codeChallenge,
  code_challenge_method: "S256",
  state: state,
});

window.location.href = authUrl;
```

PKCE is required
All authorization requests must include a code_challenge. See OAuth Flow for full details on generating PKCE values.
## Step 2 — Exchange code for tokens

After the user authenticates, Potato redirects to your callback URL with ?code=AUTH_CODE&state=STATE in the query string. Your backend exchanges this code for tokens by calling POST /auth/token.

```
curl -X POST "https://potato.coditas.org/auth/token" \
  -H "Content-Type: application/json" \
  -d '{
    "grant_type":    "authorization_code",
    "code":          "<AUTH_CODE_FROM_CALLBACK>",
    "redirect_uri":  "https://yourapp.com/callback",
    "client_id":     "<YOUR_CLIENT_ID>",
    "client_secret": "<YOUR_CLIENT_SECRET>",
    "code_verifier": "<YOUR_CODE_VERIFIER>"
  }'
```

You'll receive:

```
{
  "access_token":  "eyJhbGciOiJSUzI1NiIs...",
  "token_type":    "Bearer",
  "expires_in":    604800,
  "refresh_token": "a3f8c9d2e1b0...",
  "id_token":      "eyJhbGciOiJSUzI1NiIs...",
  "scope":         "openid profile email"
}
```

Token	Purpose	Lifetime
access_token	JWT used to call protected APIs (Employee Data, User Info, etc.)	7 days
id_token	JWT containing the user's profile — name, email, picture	7 days
refresh_token	Opaque token to get a new access token without re-authenticating	30 days

See Token Exchange for the full request/response reference and error handling.

## Step 3 — Call the API

Use the access_token from Step 2 in the Authorization header. That's it.

```
curl -X GET "https://potato.coditas.org/api/v1/employees" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -H "X-Potato-Origin: https://yourapp.coditas.org"
```

Origin Header
Production apps must include X-Potato-Origin (server calls) or the browser's Origin header matching a registered Authorised URL. Non-production apps can skip this — see Employee Data API for details.

See Employee Data API for all available endpoints, query parameters, and response fields.

## Try It Out

Want to test the full flow right now? Use the OAuth Flow Tester — enter your Client ID and Secret, authenticate with Google, and see your tokens.

## Next Steps
OAuth Flow — Full authorization flow details and PKCE reference
Token Exchange — Complete token endpoint reference
User Info — Fetch the authenticated user's profile
Employee Data API — Query employee records
