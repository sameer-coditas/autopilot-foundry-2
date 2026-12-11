<!-- Source: https://potato.coditas.org/docs/auth/logout (Potato v4.3.0), saved 2026-12-11 -->

# Logout

Revoke the user's refresh token and end their Potato session.

## Endpoint
POST
/auth/logout
## Headers
Header	Value
Authorization	Bearer <access_token>
## Request Body
Field	Required	Description
refresh_token	Yes	The refresh token to revoke
## Example Request

```
curl -X POST http://localhost:3010/auth/logout \
  -H "Authorization: Bearer eyJhbGciOiJSUzI1NiIs..." \
  -H "Content-Type: application/json" \
  -d '{
    "refresh_token": "a3f8c9d2e1b0..."
  }'
```

## Response

```
{
  "success": true,
  "message": "Logged out successfully"
}
```

Client-side cleanup
After calling logout, make sure to clear the access token, ID token, and refresh token from your application's storage (localStorage, cookies, etc.).
