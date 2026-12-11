<!-- Source: https://potato.coditas.org/docs/auth/userinfo (Potato v4.3.0), saved 2026-12-11 -->

# User Info

Fetch the authenticated user's profile information using a valid access token.

## Endpoint
GET
/auth/userinfo
## Headers
Header	Value
Authorization	Bearer <access_token>
## Example Request

```
curl http://localhost:3010/auth/userinfo \
  -H "Authorization: Bearer eyJhbGciOiJSUzI1NiIs..."
```

## Response

```
{
  "sub": "user-uuid",
  "name": "Aman Kumar",
  "email": "aman.kumar@coditas.com",
  "picture": "https://lh3.googleusercontent.com/a/...",
  "email_verified": true
}
```

## Error Responses
Status	Reason
401 Unauthorized	Missing or invalid access token
401 Unauthorized	Token has expired (re-authenticate or use refresh token)
