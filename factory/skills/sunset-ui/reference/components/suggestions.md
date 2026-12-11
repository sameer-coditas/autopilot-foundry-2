---
name: components/suggestions.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/suggestions.md.

# Suggestions

Questions to ask, as pills or as a tab on the top edge of an input.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Suggestions } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Pills: buttons. Tab mode: a tab `button` (`aria-expanded`) opening a `menu` of `menuitem`.
- **Keyboard:** ArrowDown on the open tab enters the list; ArrowDown/ArrowUp move (wrapping); Home/End jump; Enter picks; closing returns focus to the tab.

## Pills

A row of small pills that rise in one after another each time it appears. `onPick` gets the question and the pill that was clicked.

```tsx
"use client"

import * as React from "react"
import { Suggestions, Stack } from "@coditas-ai/sunset-ui"

const ITEMS = ["What is moving in the pipeline?", "Which deals are at risk this quarter?", "Which risks need me today?"]

export default function SuggestionsPills() {
  const [asked, setAsked] = React.useState<string>("Nothing yet")
  return (
    <Stack gap={3}>
      <Suggestions items={ITEMS} onPick={(text) => setAsked(text)} />
      <div style={{ fontSize: "0.75rem" }}>Asked: {asked}</div>
    </Stack>
  )
}
```

#### Suggestions

Questions to ask, offered in two shapes. `pills` is a row of small pills that rise in one after another, like cards dealt off a stack, each time the row appears. `tab` is a "Suggestions" tab for the top edge of an input, whose chevron opens the questions as a list above it. Renders nothing when `items` is empty.

| Prop | Type | Default | Description |
|---|---|---|---|
| `disabled?` | `boolean` | `false` | Disable every suggestion, for example while an answer is on its way. |
| `items` | `string[]` | — | The questions. |
| `mode?` | `"pills" \| "tab"` | `"pills"` | `pills`: a row of pills. `tab`: a tab with a list. |
| `onOpenChange?` | `(open: boolean) => void` | — | `tab` mode: called with the new state when the tab is clicked or a question is picked. |
| `onPick` | `(text: string, anchor: HTMLElement) => void` | — | Called with the question and the element that was clicked (for example, to animate from where it was). In `tab` mode the list closes too. |
| `open?` | `boolean` | `false` | `tab` mode: whether the list is open. Pair with `onOpenChange`. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Tab

`mode="tab"` is a "Suggestions" tab for the top edge of an input; its chevron opens the questions as a list above it. You hold the open state with `open` and `onOpenChange`.

```tsx
"use client"

import * as React from "react"
import { Composer, ComposerTextarea, Suggestions } from "@coditas-ai/sunset-ui"

const ITEMS = ["Which risks need me today?", "What did we promise customers this week?"]

export default function SuggestionsTab() {
  const [open, setOpen] = React.useState(true)
  return (
    <>
      <Suggestions mode="tab" items={ITEMS} open={open} onOpenChange={setOpen} onPick={() => {}} />
      <Composer>
        <ComposerTextarea placeholder="Ask anything…" />
      </Composer>
    </>
  )
}
```
