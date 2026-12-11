---
name: components/answer-actions.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/answer-actions.md.

# AnswerActions

The row under an answer: copy it, and rate it good or bad.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { AnswerActions } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Named icon buttons (copy, "Good answer", "Bad answer"); the rating buttons use `aria-pressed`.
- **Keyboard:** Tab moves through them; Enter or Space activates.

## Default

Copy shows a check for a moment. A thumb stays filled once pressed; pressing it again clears the rating. `onRate` hears the change.

```tsx
"use client"

import * as React from "react"
import { AnswerActions, Stack } from "@coditas-ai/sunset-ui"

export default function AnswerActionsDefault() {
  const [rating, setRating] = React.useState<string>("none")
  return (
    <Stack gap={2}>
      <div>Three deals are at risk this quarter.</div>
      <AnswerActions text="Three deals are at risk this quarter." onRate={(r) => setRating(r ?? "none")} />
      <div style={{ fontSize: "0.75rem" }}>Rating: {rating}</div>
    </Stack>
  )
}
```

#### AnswerActions

The row under an assistant's answer: copy it, and rate it good or bad. Copy shows a check for 1.5 seconds. A rating is pressed in (filled); pressing the same thumb again clears it. Where the clipboard is missing, copy does nothing.

| Prop | Type | Default | Description |
|---|---|---|---|
| `onRate?` | `(rating: "down" \| "up" \| null) => void` | — | Called with `"up"`, `"down"` or `null` (cleared) when the rating changes. Without it the rating is only shown on screen. |
| `text` | `string` | — | The answer's text, which the copy button puts on the clipboard. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
