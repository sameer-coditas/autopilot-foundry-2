<!-- Source: https://potato.coditas.org/docs/auth/register-app (Potato v4.3.0), saved 2026-12-11 -->

# Register Application

Before your app can use Potato for authentication and employee data access, you need to register it. Choose an environment that determines how credentials are issued and what data your app receives.

## Environments
Aspect	Non-Production	Production
Approval	Instant — no approval needed	Requires Potato admin approval
Credentials	Issued immediately on registration	App admin generates after approval
Employee Data	Deterministic fake data for sensitive fields	Real data
Origin Validation	None — flexible for localhost, CI, dev servers	Enforced against registered Authorised URLs
Use Case	Development, QA, staging, UAT — one set for all	Live production environment only
Start with Non-Production
Most teams should register a non-prod app first to build and test their integration. When you're ready to go live, register a separate production app.
## Endpoint
POST
/auth/applications

Requires a valid access token (Bearer auth).

## Request Body
Field	Type	Required	Description
name	string	Yes	Application name (2–255 characters)
description	string	No	Short description (max 1000 chars)
appType	string	No	One of: web, mobile, desktop. Defaults to web.
environment	string	Yes	production or non_production
businessReason	string	Prod only	Why this app needs access to real employee data
authorisedUrls	string[]	Prod only	Domains allowed to call the Employee Data API
## Non-Production Example

```
curl -X POST https://potato.coditas.org/auth/applications \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{
    "name": "My App Dev",
    "description": "Project management tool (dev/QA/staging)",
    "environment": "non_production"
  }'
```

Response includes clientId and clientSecret immediately:

```
{
  "success": true,
  "application": {
    "appCode": "my-app-dev-a1b2",
    "clientId": "61bac584-dd58-416d-b61f-8fc5aa5b9872",
    "clientSecret": "04ddb7a5a4ae7fd0bfe864d4a184a988...",
    "name": "My App Dev",
    "environment": "non_production",
    "approvalStatus": "approved"
  }
}
```

## Production Example

```
curl -X POST https://potato.coditas.org/auth/applications \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{
    "name": "My App",
    "description": "Project management tool (production)",
    "environment": "production",
    "businessReason": "Employee directory and project assignment features",
    "authorisedUrls": [
      "https://my-app.coditas.org",
      "https://api.my-app.coditas.org"
    ]
  }'
```

Production apps do not receive credentials immediately. The response confirms submission:

```
{
  "success": true,
  "application": {
    "appCode": "my-app-x9y4",
    "name": "My App",
    "environment": "production",
    "approvalStatus": "pending"
  },
  "message": "Production app submitted for admin review."
}
```

Production credential flow
After a Potato admin approves your app, visit the app's
Overview
page on the Potato dashboard and click
Generate Credentials
. The client secret is shown only once — save it immediately.
Save your client_secret
The client_secret is shown only once. Potato stores a bcrypt hash — the plaintext cannot be retrieved later. Download or copy it immediately.
## Using the Developer Portal

You can also register an application through the Potato Developer Portal at /register-app. The form provides the same functionality with a visual interface, an environment toggle, and lets you download credentials as a JSON file.

## App Admin

When registering an app, the App Admin field defaults to you (the logged-in user). You can change it by searching for any Coditas employee by name or email — the autocomplete fetches results from the employee directory. The app admin is responsible for managing the app, generating credentials, enabling fields, and handling archive/restore operations.

## Team Members

Every app can have multiple admins. Any admin can add or remove others from Manage Team Members in the app sidebar. An app always keeps at least one admin. New admins get an email with a link to the app.

## Updating Callback & Authorised URLs

After registration, the app admin (or a Potato platform admin) can update callback URLs and authorised URLs from the app's Overview page. Each URL section has its own Edit button with independent Save/Cancel controls.

PATCH
/auth/applications/:appCode

Requires a valid access token. Only the app admin or a Potato platform admin can make changes.

Field	Type	Description
authorisedUrls	string[]	Updated list of authorised origins. Production apps must have at least one.

```
curl -X PATCH https://potato.coditas.org/auth/applications/my-app-x9y4 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <ACCESS_TOKEN>" \
  -d '{
    "authorisedUrls": [
      "https://my-app.coditas.org",
      "https://api.my-app.coditas.org"
    ]
  }'
```

Partial updates supported
You can update authorisedUrls via this endpoint. Only the provided fields are modified.
## Next Steps

Once you have your client_id and client_secret, proceed to the OAuth Flow guide to implement the "Login with Coditas" button, or use the Client Credentials grant for server-to-server API access. To learn about archiving or restoring apps, see the App Lifecycle guide.
