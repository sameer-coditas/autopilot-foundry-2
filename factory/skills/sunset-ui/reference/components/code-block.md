---
name: components/code-block.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/code-block.md.

# CodeBlock

A block of code or JSON in the mono font, on a muted surface that scrolls sideways. Optional line numbers and a highlighted range.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { CodeBlock } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Preformatted code; line numbers are hidden from screen readers.
- **Keyboard:** The block takes focus, so arrows scroll it.

## Default

Pass the code as one string. It keeps its spacing and line breaks and scrolls sideways when a line is too long; nothing wraps and nothing is coloured.

```tsx
import { CodeBlock } from "@coditas-ai/sunset-ui"

export default function CodeBlockDefault() {
  return (
    <CodeBlock>
      {`{
  "id": "run_8f2c41",
  "status": "succeeded",
  "input": { "customer": "Acme Corp", "items": 3, "currency": "INR", "notes": "Deliver to the Pune warehouse before Friday" }
}`}
    </CodeBlock>
  )
}
```

#### CodeBlock

A block of code or JSON in the mono font, on a muted surface that scrolls sideways. No syntax colouring. `lineNumbers` adds a number column (from `startLine`), and `highlight` lights up a range of lines and scrolls it into view each time it changes (for a source view that follows the cursor elsewhere on the page).

| Prop | Type | Default | Description |
|---|---|---|---|
| `children` | `string` | — | The code, as one string. Lines split on `\n`. |
| `highlight?` | `{ from: number; to?: number \| undefined; }` | `none` | Lines `from` to `to` (inclusive, in the same numbering as `startLine`; `to` defaults to `from`) get a tinted background. When it changes, the block scrolls (itself, never the page) to show it. |
| `lineNumbers?` | `boolean` | `false` | Shows a line number before each line. |
| `maxHeight?` | `string \| number` | — | The tallest the block grows (number = px, or any CSS length) before it scrolls down too. Default: as tall as the code. |
| `startLine?` | `number` | `1` | The number of the first line, when the block is part of a longer file. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Line numbers and a highlighted range

`lineNumbers` numbers each line, from `startLine` when the block is part of a longer file. `highlight={{ from, to }}` tints those lines, and each time it changes the block scrolls to show them (the block only, never the page, and not on the first render). `maxHeight` caps the height so a long file scrolls down too. Click the buttons to move the range.

```tsx
"use client"

import { useState } from "react"
import { Button, CodeBlock, Stack } from "@coditas-ai/sunset-ui"

const SOURCE = `export async function quote(input) {
  const customer = await lookup(input.customerId)
  const [price, stock] = await Promise.all([
    pricing(input.items),
    inventory(input.items),
  ])
  if (!stock.ok) return { status: "waitlist" }
  return { status: "quoted", price, customer }
}`

const STEPS = [
  { label: "Look up", from: 13 },
  { label: "Price and stock", from: 14, to: 17 },
  { label: "Return", from: 18, to: 19 },
]

export default function CodeBlockLines() {
  const [lit, setLit] = useState(STEPS[1])
  return (
    <Stack gap={3}>
      <Stack direction="row" gap={2}>
        {STEPS.map((step) => (
          <Button key={step.label} size="small" variant={lit === step ? "default" : "secondary"} onClick={() => setLit(step)}>
            {step.label}
          </Button>
        ))}
      </Stack>
      <CodeBlock lineNumbers startLine={12} highlight={lit} maxHeight={160}>
        {SOURCE}
      </CodeBlock>
    </Stack>
  )
}
```
