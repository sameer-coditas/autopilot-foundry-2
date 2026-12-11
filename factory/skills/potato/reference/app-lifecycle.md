<!-- Source: https://potato.coditas.org/docs/auth/app-lifecycle (Potato v4.3.0), saved 2026-12-11 -->

# App Lifecycle

Applications on Potato follow a lifecycle with support for archiving and restoring. This allows app admins to safely take apps offline without permanently deleting them, and restore them later if needed.

## Lifecycle States
Status	Description
active	App is live. OAuth tokens can be issued and API access works normally.
archive_pending	Production apps only. Archive request submitted, awaiting Potato admin approval.
archived	App is offline. OAuth tokens cannot be issued and API access is blocked. A 15-day retention period begins.
restore_pending	Production apps only. Restore request submitted, awaiting Potato admin approval.
## State Transitions

```
active ──► archive_pending ──► archived ──► restore_pending ──► active
              (prod only)                    (prod only)

active ──────────────────► archived ──────────────────────► active
              (non-prod: instant)       (non-prod: instant)
```

## Non-Production vs Production
Aspect	Non-Production	Production
Archive	Instant — app admin archives directly, no approval needed	Requires Potato admin approval
Restore	Instant — app admin restores directly from My Apps	Requires Potato admin approval
Credentials on archive	Kept intact — same credentials work after restore	Invalidated — client ID and secret are nulled
Credentials after restore	Existing credentials remain valid	App admin must generate new credentials from Overview
Email notifications	None	App admin and Potato admins notified at each step
## Archiving an App

To archive an app, navigate to the app's detail page and click Archive App in the left sidebar. You'll be asked to confirm by typing the app code.

POST
/auth/applications/:appCode/archive

Requires a valid access token. Only the app admin or a Potato platform admin can archive an app.

### What happens when an app is archived
The app's OAuth tokens can no longer be issued — login attempts will fail.
API access using the app's credentials is blocked.
For production apps, the client ID and client secret are invalidated immediately.
The app appears under the Archived Apps tab on the Dashboard.
A 15-day retention period begins. After 15 days, the app and all related data are permanently deleted.
15-day deletion window
Archived apps are permanently deleted after 15 days. If you need to restore the app, do so before the retention period expires. This action cannot be undone.
## Restoring an App

To restore an archived app, find it under the Archived Apps tab on your Dashboard, click into it, and select Restore App from the sidebar.

POST
/auth/applications/:appCode/restore

Requires a valid access token. Only the app admin or a Potato platform admin can restore an app.

### What happens when an app is restored
The app returns to active status and appears under Active Apps.
The 15-day deletion countdown is cancelled.
Non-production apps: Existing credentials remain valid. No further action needed.
Production apps: Credentials were invalidated during archive. The app admin must visit the Overview page and click Generate Credentials to get a new client ID and secret. The old credentials will not work.
Production restore = new credentials
When a production app is restored, the old client ID and secret no longer exist. You'll need to update your application's configuration with the newly generated credentials.
## Admin Review (Production Only)

For production apps, archive and restore requests appear in the Potato admin's App Requests page under dedicated tabs:

Archive App Requests — pending archive requests with badge count
Restore App Requests — pending restore requests with badge count

Admins can approve or reject each request with an optional reason. The app admin is notified of the decision via email.

POST
/auth/applications/:appCode/review-archive
Field	Type	Description
decision	string	approved or rejected
reason	string	Optional reason (shown to app admin in rejection email)
## Automatic Cleanup

A scheduled cron job runs daily to permanently delete apps that have been archived for more than 15 days. This removes the application record and all related data (tokens, field requests, application fields) from the database. This process is irreversible.
