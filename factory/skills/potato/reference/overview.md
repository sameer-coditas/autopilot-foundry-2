<!-- Source: https://potato.coditas.org/docs/auth/overview (Potato v4.3.0), saved 2026-12-11 -->

# Authentication & SSO

Potato provides a centralised OAuth 2.0 / OpenID Connect identity layer for every Coditas application. A single integration gives your app secure login powered by Google Workspace SSO.

## How it works

Potato implements the Authorization Code flow with PKCE (Proof Key for Code Exchange). This is the industry-standard approach for web, mobile, and desktop applications.

Your app redirects the user to Potato's /auth endpoint with a PKCE challenge.
Potato redirects to Google Workspace for single sign-on.
After authentication, Google redirects back to Potato with an authorization code.
Potato validates the code, creates a session, and redirects to your app's callback URL.
Your app exchanges the authorization code for tokens via POST /auth/token.
Use the access_token to call protected APIs like /auth/userinfo.
## Available Endpoints
Method	Endpoint	Description
POST	/auth/applications	Register a new application
GET	/auth	Start the OAuth authorization flow
POST	/auth/token	Exchange authorization code for tokens
GET	/auth/userinfo	Get authenticated user's profile
POST	/auth/logout	Revoke refresh token and logout
## Environments

When registering your app, choose an environment:

Non-Production — Instant credentials, no approval needed. The Employee Data API returns deterministic fake data for sensitive fields (phone, salary, DOB, etc.) while keeping identity fields real. Use one registration for all dev, QA, staging, and UAT environments.
Production — Requires Potato admin approval. Returns real employee data. Origin validation is enforced against your registered Authorised URLs.
## Getting Started

To integrate Potato into your application, start by registering your app to obtain a client_id and client_secret. Then follow the OAuth Flow guide to implement the login redirect.

Domain Restriction
Potato only authenticates users with a @coditas.com Google Workspace account. External users will be rejected at the Google sign-in step.
