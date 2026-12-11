<!-- Source: https://potato.coditas.org/docs/auth/token-exchange (Potato v4.3.0), saved 2026-12-11 -->

# Token Exchange

Exchange the authorization code received in the callback for access, ID, and refresh tokens.

## Endpoint
POST
/auth/token
## Request Body

Send as application/json:

Field	Required	Description
grant_type	Yes	Must be authorization_code
code	Yes	The authorization code from the callback
redirect_uri	Yes	Must match the redirect_uri used in the /auth request
client_id	Yes	Your application's client ID
client_secret	Yes	Your application's client secret
code_verifier	Yes	The PKCE code verifier generated in Step 1 of the OAuth flow
## Example Request

```
curl -X POST http://localhost:3010/auth/token \
  -H "Content-Type: application/json" \
  -d '{
    "grant_type": "authorization_code",
    "code": "AUTH_CODE_FROM_CALLBACK",
    "redirect_uri": "http://localhost:3000/callback",
    "client_id": "YOUR_CLIENT_ID",
    "client_secret": "YOUR_CLIENT_SECRET",
    "code_verifier": "YOUR_PKCE_VERIFIER"
  }'
```

## Response

On success, the API returns three tokens:

```
{
  "access_token": "eyJhbGciOiJSUzI1NiIs...",
  "id_token": "eyJhbGciOiJSUzI1NiIs...",
  "refresh_token": "a3f8c9d2e1b0...",
  "token_type": "Bearer",
  "expires_in": 604800
}
```

### Token Details
Token	Format	Lifetime	Purpose
access_token	RS256 JWT	7 days	Call protected APIs (e.g. /auth/userinfo)
id_token	RS256 JWT	7 days	Contains user identity claims (name, email, picture)
refresh_token	Opaque (hex)	30 days	Obtain new access tokens without re-authentication
Token Verification
Access and ID tokens are signed with RS256. You can verify them using the public key available at /.well-known/jwks.json or the OpenID configuration at /.well-known/openid-configuration.
Local verification does not see revocation
Potato blocks deactivated users and revoked tokens on its own endpoints. If your app verifies tokens locally using the JWKS, it will keep accepting an access token until it expires. For a revocation-aware check, call /auth/userinfo with the access token.
## Refresh Token Grant

When an access token expires (after 7 days), use the refresh token to obtain a new access token without requiring the user to log in again. This keeps the user's session alive seamlessly.

### Request Body

Send as application/json:

Field	Required	Description
grant_type	Yes	Must be refresh_token
refresh_token	Yes	The refresh token received from the initial token exchange
client_id	Yes	Your application's client ID
client_secret	Yes	Your application's client secret
### Example Request

```
curl -X POST https://potato.coditas.org/auth/token \
  -H "Content-Type: application/json" \
  -d '{
    "grant_type": "refresh_token",
    "refresh_token": "YOUR_REFRESH_TOKEN",
    "client_id": "YOUR_CLIENT_ID",
    "client_secret": "YOUR_CLIENT_SECRET"
  }'
```

### Response

A successful refresh returns a new access token, ID token, and a rotated refresh token:

```
{
  "access_token": "eyJhbGciOiJSUzI1NiIs...",
  "id_token": "eyJhbGciOiJSUzI1NiIs...",
  "refresh_token": "b7d9e4f1c2a3...",
  "token_type": "Bearer",
  "expires_in": 604800
}
```

Refresh token rotation
Each time you use a refresh token, a new one is returned and the old one is invalidated. Always store and use the latest refresh token. If you replay an old refresh token, it will be rejected.
Refresh token lifetime
Refresh tokens expire after 30 days of inactivity. If the user hasn't used your app for 30 days, they will need to log in again via the OAuth flow.
## Client Credentials Grant

For server-side or machine-to-machine API calls (no user context), use theclient_credentials grant type. This is the simplest way to obtain an access token for calling the Employee Data API.

### Request Body

Send as application/x-www-form-urlencoded:

Field	Required	Description
grant_type	Yes	Must be client_credentials
client_id	Yes	Your application's client ID
client_secret	Yes	Your application's client secret
### Example Request

```
curl -X POST https://potato.coditas.org/auth/token \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=client_credentials&client_id=YOUR_CLIENT_ID&client_secret=YOUR_CLIENT_SECRET"
```

### Response

```
{
  "access_token": "eyJhbGciOiJSUzI1NiIs...",
  "token_type": "Bearer",
  "expires_in": 604800,
  "scope": "api"
}
```

No refresh token:
The client_credentials grant does not issue a refresh token or ID token. When the access token expires, request a new one using the same client credentials.
## Next Steps

Use the access_token to fetch the authenticated user's profile: User Info, or call the Employee Data API.
