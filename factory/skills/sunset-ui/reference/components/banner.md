---
name: components/banner.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/banner.md.

# Banner

A full-width notice across the top of a page or app.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Banner } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `status`; the icon matches the tone, so the tone is not only a colour.
- **Keyboard:** Its action and the dismiss button: Tab and Enter.
- **Notes:** Say what applies and until when in the text; the colour adds nothing a screen reader hears.

## Default

A strip for a notice that applies to everything under it: a trial ending, planned maintenance, a read-only mode. Put it above the TopBar or first in the page. `tone` is `neutral`, `info` (the default), `success`, `warning` or `destructive`; each has its own icon, so the tone never rests on colour alone. `action` puts a control at the end, such as a small Button or a Link; `dismissible` adds a × (`onDismiss` is called after it hides). It renders `role="status"`, so a banner that appears later is announced without interrupting. For a message about one part of the page, use Alert.

```tsx
import { Banner, Button, Link, Stack } from "@coditas-ai/sunset-ui"

export default function BannerDefault() {
  return (
    <Stack gap={3}>
      <Banner action={<Button variant="secondary" size="xsmall">Upgrade</Button>} dismissible>
        Your trial ends in 3 days.
      </Banner>
      <Banner tone="warning">
        Maintenance on Sunday from 02:00 to 04:00 UTC. <Link href="#status">Status page</Link>
      </Banner>
      <Banner tone="neutral">You are viewing this workspace as a guest. Changes are off.</Banner>
    </Stack>
  )
}
```

#### Banner

A full-width strip across the top of a page or app, for a notice that applies to everything under it: a trial ending, maintenance, a read-only mode. Put it above the TopBar or at the top of the page. For a message about one part of the page, use Alert.

| Prop | Type | Default | Description |
|---|---|---|---|
| `action?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | A control at the end of the strip, such as a small Button or a Link. |
| `dismissible?` | `boolean` | `false` | Show a × button that hides the banner. |
| `onDismiss?` | `() => void` | — | Called when the × is pressed, after the banner hides itself. |
| `tone?` | `"destructive" \| "info" \| "neutral" \| "success" \| "warning"` | `"info"` | The colour, with an icon of its own so the tone never rests on colour alone. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
