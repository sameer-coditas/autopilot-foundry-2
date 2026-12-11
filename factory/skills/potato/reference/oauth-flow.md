<!-- Source: https://potato.coditas.org/docs/auth/oauth-flow (Potato v4.3.0), saved 2026-12-11 -->

# OAuth Flow

Implement "Login with Coditas" by redirecting users to Potato's authorization endpoint. This guide walks through the complete Authorization Code + PKCE flow.

## Prerequisites
A registered application with client_id and client_secret (Register App)
At least one callback URL configured during registration
## Step 1: Generate PKCE Challenge

Before redirecting the user, generate a PKCE code verifier and challenge. The verifier stays on your server; the challenge goes to Potato.

```
// Generate a random code_verifier (43-128 chars, URL-safe)
const codeVerifier = crypto.randomBytes(32)
  .toString('base64url');

// SHA-256 hash it → code_challenge
const codeChallenge = crypto
  .createHash('sha256')
  .update(codeVerifier)
  .digest('base64url');
```

## Step 2: Redirect to /auth
GET
/auth
### Query Parameters
Parameter	Required	Description
client_id	Yes	Your application's client ID
redirect_uri	Yes	Must match one of your registered callback URLs
response_type	Yes	Must be code
scope	Yes	Space-separated scopes, e.g. openid profile email
code_challenge	Yes	PKCE code challenge (base64url-encoded SHA-256 hash)
code_challenge_method	Yes	Must be S256
state	Recommended	Opaque value for CSRF protection, returned unchanged in callback
### Example Redirect

```
const authUrl = new URL('http://localhost:3010/auth');
authUrl.searchParams.set('client_id', CLIENT_ID);
authUrl.searchParams.set('redirect_uri', 'http://localhost:3000/callback');
authUrl.searchParams.set('response_type', 'code');
authUrl.searchParams.set('scope', 'openid profile email');
authUrl.searchParams.set('code_challenge', codeChallenge);
authUrl.searchParams.set('code_challenge_method', 'S256');
authUrl.searchParams.set('state', myRandomState);

window.location.href = authUrl.toString();
```

## Step 3: Handle the Callback

After the user signs in with Google, Potato redirects to your redirect_uri with an authorization code:

```
https://your-app.com/callback?code=AUTH_CODE&state=myRandomState
```

Verify the state matches what you sent, then exchange the code for tokens. See Token Exchange.

## Flow Diagram

```
Your App          Potato             Google
   │                  │                  │
   ├─ GET /auth ──────►                  │
   │                  ├── redirect ──────►
   │                  │                  │
   │                  │    user logs in  │
   │                  │                  │
   │                  ◄── callback ──────┤
   │                  │                  │
   ◄── redirect ──────┤                  │
   │  ?code=...       │                  │
   │                  │                  │
   ├─ POST /token ────►                  │
   │                  │  validate PKCE   │
   ◄── tokens ────────┤                  │
```

## Next Steps

Exchange the authorization code for tokens: Token Exchange
