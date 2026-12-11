---
name: components/rating-group.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/rating-group.md.

# RatingGroup

Five stars where each one is its own toggle, for picking levels in a filter.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { RatingGroup } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `group` of toggle buttons, one per value, each named by its value.
- **Keyboard:** Tab moves through the values; Enter or Space picks one.

## Default

Each star switches on and off by itself, so 4 and 5 can be picked without 1 to 3. `value` is the picked levels as an array of numbers in ascending order, with `onValueChange` (or `defaultValue`). `labels` names each star for screen readers and its tooltip, lowest first. Name the group with `aria-label`. For a score that fills up to a value, this isn't the component.

```tsx
"use client"

import * as React from "react"
import { RatingGroup, Stack } from "@coditas-ai/sunset-ui"

const LEVELS = ["Beginner", "Learner", "Practitioner", "Proficient", "Expert"]

export default function RatingGroupDefault() {
  const [levels, setLevels] = React.useState<number[]>([4, 5])
  return (
    <Stack align="center" gap={2}>
      <RatingGroup aria-label="Python proficiency" labels={LEVELS} value={levels} onValueChange={setLevels} />
      <span style={{ fontSize: "0.8125rem" }}>{levels.length ? levels.map((l) => LEVELS[l - 1]).join(", ") : "Any level"}</span>
    </Stack>
  )
}
```

#### RatingGroup

Five stars where each one is its own toggle, for picking levels in a filter: 4 and 5 together pick those two levels and leave 1 to 3 unlit. Not a rating that fills up to a value.

| Prop | Type | Default | Description |
|---|---|---|---|
| `defaultValue?` | `number[]` | `none` | The levels a group starts with when `value` isn't set. |
| `disabled?` | `boolean` | `false` | Disables every star. |
| `labels?` | `string[]` | — | Each star's name for screen readers and its tooltip, lowest first: five strings. Default: `"1 star"` to `"5 stars"`. |
| `onValueChange?` | `(value: number[]) => void` | — | Called with the picked levels, in ascending order, each time a star is switched. |
| `value?` | `number[]` | — | The picked levels (1 to 5), for a controlled group. |
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
