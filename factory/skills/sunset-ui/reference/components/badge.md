---
name: components/badge.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/badge.md.

# Badge

A small label for status or a count.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Badge, BadgeProps } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Text.
- **Keyboard:** None.
- **Notes:** Its words carry the meaning; the colour only supports them.

## Default

Five styles: filled, secondary, destructive, ghost and link.

```tsx
import { Badge, Stack } from "@coditas-ai/sunset-ui"

export default function BadgeDefault() {
  return (
    <Stack direction="row" justify="center" wrap gap={2}>
      <Badge>Default</Badge>
      <Badge variant="secondary">Secondary</Badge>
      <Badge variant="destructive">Destructive</Badge>
      <Badge variant="ghost">Ghost</Badge>
      <Badge variant="link">Link</Badge>
    </Stack>
  )
}
```

#### Badge

| Prop | Type | Default | Description |
|---|---|---|---|
| `dot?` | `boolean` | `false` | A small dot in the badge's text colour before the text, for a live state (Active, Overdue) rather than a category. |
| `onRemove?` | `() => void` | — | Adds an × button after the text that calls this, for a value the user can take back out (a filter, a picked tag). |
| `removeLabel?` | `string` | — | The × button's accessible name. Default: `"Remove"` followed by the badge's text when it is a string ("Remove React"). |
| `size?` | `"count" \| "default" \| "large"` | `"default"` | `default` is 20px tall; `large` is 28px tall with wider side padding (the text stays 12px); `count` is an 18px round pill for a number in a tab, a chip or on an icon's corner. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "gold" \| "info" \| "link" \| "orange" \| "outline" \| "pink" \| "secondary" \| "success" \| "teal" \| "violet" \| "warning"` | `"default"` | Visual style: `default` (filled primary), `secondary`, `destructive`, `success`, `warning`, `info`, `violet`, `gold`, `orange`, `teal` and `pink` (tinted pills; pink is a magenta, apart from warning's raspberry), `outline` (a border, no fill: a quiet label), `ghost` (no background until hovered) or `link` (text that underlines on hover). |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BadgeProps

```ts
Sealed<DetailedHTMLProps<HTMLAttributes<HTMLSpanElement>, HTMLSpanElement>> & { variant?: "default" | "destructive" | "ghost" | "gold" | "info" | "link" | "orange" | "outline" | "pink" | "secondary" | "success" | "teal" | "violet" | "warning" | null | undefined; size?: "count" | "default" | "large" | null | undefined; dot?: boolean | undefined; onRemove?: (() => void) | undefined; removeLabel?: string | undefined; }
```

## Status

`success`, `warning` and `info` for a state, next to `destructive`; `violet` and `gold` are for categories that are not a state.

```tsx
import { Badge, Stack } from "@coditas-ai/sunset-ui"

export default function BadgeStatus() {
  return (
    <Stack direction="row" justify="center" wrap gap={2}>
      <Badge variant="success">Success</Badge>
      <Badge variant="warning">Warning</Badge>
      <Badge variant="info">Info</Badge>
      <Badge variant="destructive">Destructive</Badge>
      <Badge variant="violet">Violet</Badge>
      <Badge variant="gold">Gold</Badge>
    </Stack>
  )
}
```

## Size

`size="large"` is 28px tall with 12px side padding; the default is 20px. The text stays 12px.

```tsx
import { Badge, Stack } from "@coditas-ai/sunset-ui"

export default function BadgeSize() {
  return (
    <Stack direction="row" align="center" gap={2}>
      <Badge>Default</Badge>
      <Badge size="large">Large</Badge>
      <Badge size="large" variant="warning">Act now</Badge>
    </Stack>
  )
}
```

## More tones

`orange`, `teal` and `pink` (a magenta, apart from warning's raspberry) tell more categories apart; `outline` is a quiet label with a border and no fill.

```tsx
import { Badge, Stack } from "@coditas-ai/sunset-ui"

export default function BadgeTones() {
  return (
    <Stack direction="row" justify="center" wrap gap={2}>
      <Badge variant="orange">Orange</Badge>
      <Badge variant="teal">Teal</Badge>
      <Badge variant="pink">Pink</Badge>
      <Badge variant="outline">Read only</Badge>
    </Stack>
  )
}
```

## Dot, remove and count

`dot` puts a small dot in the text colour before the text, for a live state. `onRemove` adds an × that takes the value back out (its name is "Remove" and the text, or `removeLabel`). `size="count"` is an 18px round pill for a number in a tab, a chip or on an icon's corner.

```tsx
"use client"

import * as React from "react"
import { Badge, Stack } from "@coditas-ai/sunset-ui"

export default function BadgeDot() {
  const [tags, setTags] = React.useState(["React", "TypeScript", "Node"])
  return (
    <Stack direction="row" align="center" justify="center" wrap gap={2}>
      <Badge variant="success" dot>Active</Badge>
      <Badge variant="warning" dot>Overdue</Badge>
      {tags.map((tag) => (
        <Badge key={tag} variant="secondary" onRemove={() => setTags(tags.filter((t) => t !== tag))}>
          {tag}
        </Badge>
      ))}
      <Badge size="count">3</Badge>
      <Badge size="count" variant="destructive">12</Badge>
    </Stack>
  )
}
```
