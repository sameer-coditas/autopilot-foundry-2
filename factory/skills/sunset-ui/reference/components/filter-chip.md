---
name: components/filter-chip.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/filter-chip.md.

# FilterChip

A chip that switches a filter on and off, with an optional coloured dot and count.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { FilterChip } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A toggle `button` (`aria-pressed`).
- **Keyboard:** Tab reaches it; Enter or Space activates it.

## Default

A pressed or unpressed button: `pressed` and `onPressedChange` control it (or `defaultPressed`). `dot` adds a dot in one of Badge's tones, `count` a number after the label. A pressed chip has a primary border and tint. Put chips in a row of your own; for one-at-a-time filters, set `pressed` from the filter you keep.

```tsx
"use client"

import * as React from "react"
import { FilterChip, Stack } from "@coditas-ai/sunset-ui"

const CHIPS = [
  { id: "all", label: "All", count: 48 },
  { id: "active", label: "Active", count: 31, dot: "success" as const },
  { id: "bench", label: "On bench", count: 9, dot: "warning" as const },
  { id: "notice", label: "On notice", count: 8, dot: "destructive" as const },
]

export default function FilterChipDefault() {
  const [active, setActive] = React.useState("all")
  return (
    <Stack direction="row" wrap gap={2}>
      {CHIPS.map((chip) => (
        <FilterChip key={chip.id} dot={chip.dot} count={chip.count} pressed={active === chip.id} onPressedChange={() => setActive(chip.id)}>
          {chip.label}
        </FilterChip>
      ))}
    </Stack>
  )
}
```

#### FilterChip

A chip that switches a filter on and off: a pressed button with an optional coloured dot and count. Put several in a row.

| Prop | Type | Default | Description |
|---|---|---|---|
| `count?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A number in a small pill after the label, such as how many rows the filter matches. |
| `dot?` | `"default" \| "destructive" \| "gold" \| "info" \| "orange" \| "pink" \| "secondary" \| "success" \| "teal" \| "violet" \| "warning"` | `none` | A small dot before the label, in one of Badge's tones: `default`, `secondary`, `destructive`, `success`, `warning`, `info`, `violet`, `gold`, `orange`, `teal` or `pink`. |
| `defaultPressed?` | `boolean` | — | The state of the toggle when initially rendered. Use `defaultPressed` if you do not need to control the state of the toggle. |
| `onPressedChange?` | `(pressed: boolean) => void` | — | The callback that fires when the state of the toggle changes. |
| `pressed?` | `boolean` | — | The controlled state of the toggle. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
