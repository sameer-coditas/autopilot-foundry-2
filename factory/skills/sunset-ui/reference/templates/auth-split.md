---
name: templates/auth-split.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/templates/auth-split.md.

# AuthSplit

A full-screen sign-in page: an animated brand wall beside a sign-in card.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { AuthSplit } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `main` with the card title as the page's `h1`; the brand wall is decorative.
- **Keyboard:** Tab moves through the form.

## Default

A wordmark, a headline and a line under it on the wall; a title, a description and the sign-in buttons in the card. Below 768px the wall is hidden and the card fills the screen (judged by the window, not this frame). The wall takes its colour from `--sunset-primary` and does not follow the theme: it always uses the light-theme values. The panel and the card follow the theme.

```tsx
import { ArrowRightIcon } from "@phosphor-icons/react/ssr"
import { AuthSplit, Button } from "@coditas-ai/sunset-ui"

// A real page is full-screen: the preview shows it at half size.
export default function AuthSplitDefault() {
  return (
    <div style={{ width: "80rem", height: "100vh", minHeight: "37.5rem", transform: "scale(0.5)", transformOrigin: "0 0" }}>
      <AuthSplit
        brand={<>Acme<b>Cloud</b><sup>™</sup></>}
        headline="Every deal, from first signal to final payment."
        subline="Accounts, deals and collections in one record, so sales and delivery work from the same numbers."
        title="Welcome back"
        description="Sign in with your company account."
      >
        <Button size="large">Continue with your account <ArrowRightIcon /></Button>
      </AuthSplit>
    </div>
  )
}
```

#### AuthSplit

A full-screen sign-in page in two halves: a brand wall at the left (an animated mesh behind your wordmark, a headline and a line under it) and a sign-in card at the right. Put the sign-in buttons in `children`; a spinner there makes the "signing you in" screen. Below 768px the brand wall is hidden and the card fills the screen. The wall takes its colour from `--sunset-auth-wall` (the theme's primary in lime, violet and outfit; near-black in the default) and its mesh from `--sunset-gradient-auth-mesh`.

| Prop | Type | Default | Description |
|---|---|---|---|
| `brand?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | The wordmark at the top left of the wall. `<b>` inside it is bolder; `<sup>` is a small ™ mark. A logo (`<img>` or `<svg>`, alone or before the name) shows 32px tall, in white if it uses `currentColor` (SLOTIFY-G024). |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | The actions: buttons, or a spinner. |
| `description?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A line under the title. It can hold inline markup: `<strong>` for an email or a role (MISA-G002). |
| `error?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `null` | A message shown as a destructive alert under the buttons. It can hold a link ("contact support"). |
| `errorTitle?` | `string` | `none` | A heading for the error alert ("Sign-in failed"). |
| `footer?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | Small text at the bottom of the card: copyright, the app version, help or terms (MISA-G001, SLOTIFY-G025, VENDR-G085). |
| `headline?` | `string` | `none` | The big line at the bottom left of the wall. |
| `subline?` | `string` | `none` | A line under the headline. |
| `title` | `string` | — | The card's title. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Error

`error` shows a destructive alert under the buttons. Without `brand`, `headline`, `subline` or `description`, the parts that are left close up with no empty gaps.

```tsx
import { AuthSplit, Button } from "@coditas-ai/sunset-ui"

// Only `title` and `error` are given: the wall is empty and the card has no description.
export default function AuthSplitError() {
  return (
    <div style={{ width: "80rem", height: "100vh", minHeight: "37.5rem", transform: "scale(0.5)", transformOrigin: "0 0" }}>
      <AuthSplit title="Sign in" error="This account has no invitation. Ask an administrator to invite you.">
        <Button size="large">Continue with your account</Button>
      </AuthSplit>
    </div>
  )
}
```

## Logo, footer and a richer error

A logo (`<img>` or `<svg>`) in `brand` shows 32px tall beside the name. `description` and `error` take inline markup: bold words, a link. `errorTitle` heads the error. `footer` is small text at the bottom of the card: copyright, version, help. With no `children` and no `error` (an access-denied card) the card ends at its description.

```tsx
import { AuthSplit, Button, Link } from "@coditas-ai/sunset-ui"

// A logo in the wordmark, a description with bold words, an error with a title and a link, and a footer.
export default function AuthSplitFooter() {
  return (
    <div style={{ width: "80rem", height: "100vh", minHeight: "37.5rem", transform: "scale(0.5)", transformOrigin: "0 0" }}>
      <AuthSplit
        brand={
          <>
            <svg viewBox="0 0 32 32" aria-hidden="true">
              <rect width="32" height="32" rx="8" fill="currentColor" />
            </svg>
            Slotify
          </>
        }
        headline="Book interviews in minutes"
        title="Join Slotify"
        description={
          <>
            You were invited as <strong>panel@coditas.com</strong>.
          </>
        }
        errorTitle="Sign-in failed"
        error={
          <>
            This account isn&apos;t registered. <Link href="mailto:support@example.com">Contact support</Link>
          </>
        }
        footer="© Coditas 2026 · v4.2.0"
      >
        <Button size="large">Continue with your account</Button>
      </AuthSplit>
    </div>
  )
}
```

## Signing you in

The same frame for the screen after the redirect: a Spinner in `children` instead of buttons. It is an example, not a separate component.

```tsx
import { AuthSplit, Spinner } from "@coditas-ai/sunset-ui"

export default function AuthSplitCallback() {
  return (
    <div style={{ width: "80rem", height: "100vh", minHeight: "37.5rem", transform: "scale(0.5)", transformOrigin: "0 0" }}>
      <AuthSplit
        brand={<>Acme<b>Cloud</b><sup>™</sup></>}
        headline="Every deal, from first signal to final payment."
        title="Signing you in"
        description="This takes a moment."
      >
        <Spinner />
      </AuthSplit>
    </div>
  )
}
```

## Email and password

A sign-in form in `children`: a `<form>` with Fields for email and password and a full-width submit. Set `error` when the sign-in fails; it shows under the form. The title is the page's `h1` and the page is its `main` landmark.

```tsx
"use client"

import * as React from "react"
import { AuthSplit, Button, Field, FieldGroup, FieldLabel, Input } from "@coditas-ai/sunset-ui"

// An email and password form in the card: a plain <form> in `children`. A real page is full-screen:
// the preview shows it at half size.
export default function AuthSplitPassword() {
  const [error, setError] = React.useState<string | null>(null)
  return (
    <div style={{ width: "80rem", height: "100vh", minHeight: "37.5rem", transform: "scale(0.5)", transformOrigin: "0 0" }}>
      <AuthSplit
        brand={<>Acme<b>Cloud</b></>}
        headline="Every deal, from first signal to final payment."
        title="Sign in"
        description="Use your work email."
        error={error}
      >
        <form
          onSubmit={(event) => {
            event.preventDefault()
            setError("That email and password don't match.")
          }}
        >
          <FieldGroup>
            <Field>
              <FieldLabel htmlFor="auth-email">Email</FieldLabel>
              <Input id="auth-email" type="email" autoComplete="username" required />
            </Field>
            <Field>
              <FieldLabel htmlFor="auth-password">Password</FieldLabel>
              <Input id="auth-password" type="password" autoComplete="current-password" required />
            </Field>
            <Button type="submit" fullWidth>Sign in</Button>
          </FieldGroup>
        </form>
      </AuthSplit>
    </div>
  )
}
```
