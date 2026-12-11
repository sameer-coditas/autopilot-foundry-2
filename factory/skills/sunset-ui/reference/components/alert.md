---
name: components/alert.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/alert.md.

# Alert

A message in the page: information or an error.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Alert, AlertAction, AlertDescription, AlertTitle, AlertProps } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `alert`; a status alert also shows a status icon, not only a colour. With `href` it is a link instead.
- **Keyboard:** The dismiss button: Tab and Enter; a link alert: Tab and Enter.
- **Notes:** Its title says what happened in words.

## Default

A title, a description, an icon and an optional action. Alert renders `role="alert"`: screen readers announce it as soon as it appears, and again when its content changes. That suits an error or a status that arrives while the user is on the page. For a message that is there from the start, pass a `role` prop: it replaces `alert`, for example `role="status"` (announced without interrupting) or `role="note"` (not announced).

```tsx
import { WarningCircleIcon, InfoIcon } from "@phosphor-icons/react/ssr"
import { Alert, AlertAction, AlertDescription, AlertTitle, Button, Stack } from "@coditas-ai/sunset-ui"

export default function AlertDefault() {
  return (
    <Stack gap={3}>
      <Alert>
        <InfoIcon weight="duotone" />
        <AlertTitle>Heads up</AlertTitle>
        <AlertDescription>You can add components with the package&apos;s layout props.</AlertDescription>
      </Alert>
      <Alert variant="destructive">
        <WarningCircleIcon weight="duotone" />
        <AlertTitle>Payment failed</AlertTitle>
        <AlertDescription>Your card was declined.</AlertDescription>
        <AlertAction>
          <Button variant="secondary" size="small">Retry</Button>
        </AlertAction>
      </Alert>
    </Stack>
  )
}
```

#### Alert

| Prop | Type | Default | Description |
|---|---|---|---|
| `dismissible?` | `boolean` | `false` | Show a × button that hides the alert. |
| `href?` | `string` | — | Makes the whole alert a link to this address, with a hover state. It is then a link, not an announcement. |
| `onDismiss?` | `() => void` | — | Called when the × is pressed, after the alert hides itself. |
| `shape?` | `"card" \| "default"` | `"default"` | `card` gives it the Card's corner radius and padding, to sit among Cards. |
| `variant?` | `"default" \| "destructive" \| "info" \| "success" \| "warning"` | `"default"` | `default` for neutral information (card background, bordered); `destructive`, `success`, `warning` and `info` use a tinted background, no border, and colour the text and icon. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertAction

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | A short pill before the title, such as "New" or "Beta". |
| `size?` | `"default" \| "lg"` | `"default"` | `lg` sets the title a size up, in semibold. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertProps

```ts
Sealed<DetailedHTMLProps<HTMLAttributes<HTMLDivElement>, HTMLDivElement>> & { variant?: "default" | "destructive" | "info" | "success" | "warning" | null | undefined; dismissible?: boolean | undefined; onDismiss?: (() => void) | undefined; shape?: "card" | "default" | undefined; href?: string | undefined; }
```

## Status

`success`, `warning` and `info` for a state, next to `destructive`. All but the default have no border and a tinted background.

```tsx
import { CheckCircleIcon, InfoIcon, WarningIcon, WarningCircleIcon } from "@phosphor-icons/react/ssr"
import { Alert, AlertDescription, AlertTitle, Stack } from "@coditas-ai/sunset-ui"

export default function AlertStatus() {
  return (
    <Stack gap={3}>
      <Alert variant="success">
        <CheckCircleIcon weight="duotone" />
        <AlertTitle>Saved</AlertTitle>
        <AlertDescription>Your changes are live.</AlertDescription>
      </Alert>
      <Alert variant="warning">
        <WarningIcon weight="duotone" />
        <AlertTitle>Storage almost full</AlertTitle>
        <AlertDescription>You have used 90% of your plan.</AlertDescription>
      </Alert>
      <Alert variant="info">
        <InfoIcon weight="duotone" />
        <AlertTitle>Scheduled maintenance</AlertTitle>
        <AlertDescription>Sunday, 02:00 to 03:00 UTC.</AlertDescription>
      </Alert>
      <Alert variant="destructive">
        <WarningCircleIcon weight="duotone" />
        <AlertTitle>Payment failed</AlertTitle>
        <AlertDescription>Your card was declined.</AlertDescription>
      </Alert>
    </Stack>
  )
}
```

## Dismiss

`dismissible` adds a × that hides the alert; `onDismiss` is called as it hides. It can sit next to an `AlertAction`.

```tsx
import { InfoIcon } from "@phosphor-icons/react/ssr"
import { Alert, AlertAction, AlertDescription, AlertTitle, Button, Stack } from "@coditas-ai/sunset-ui"

export default function AlertDismiss() {
  return (
    <Stack gap={3}>
      <Alert variant="info" dismissible>
        <InfoIcon />
        <AlertTitle>New version available</AlertTitle>
        <AlertDescription>Reload to get the latest changes.</AlertDescription>
      </Alert>
      <Alert dismissible>
        <InfoIcon />
        <AlertTitle>Import finished</AlertTitle>
        <AlertDescription>42 rows were added.</AlertDescription>
        <AlertAction>
          <Button variant="secondary" size="small">View</Button>
        </AlertAction>
      </Alert>
    </Stack>
  )
}
```

## Card shape, link and label

`shape="card"` gives the alert the Card's radius and padding, to sit among Cards. `href` makes the whole alert a link, with a hover state (it is then a link, not an announcement). On AlertTitle, `size="lg"` sets it a size up and `label` adds a pill such as "New" before it.

```tsx
import { Alert, AlertDescription, AlertTitle, Stack } from "@coditas-ai/sunset-ui"

export default function AlertLink() {
  return (
    <Stack gap={3}>
      <Alert shape="card" variant="info" href="#billing">
        <AlertTitle size="lg" label="New">Invoices have moved</AlertTitle>
        <AlertDescription>They are under Billing now. Open Billing.</AlertDescription>
      </Alert>
      <Alert shape="card">
        <AlertTitle label="Beta">Shared drafts</AlertTitle>
        <AlertDescription>Anyone in the workspace can edit a shared draft.</AlertDescription>
      </Alert>
    </Stack>
  )
}
```
