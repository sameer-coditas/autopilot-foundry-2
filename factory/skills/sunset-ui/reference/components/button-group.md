---
name: components/button-group.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/button-group.md.

# ButtonGroup

Joins related buttons into one control with shared borders.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ButtonGroup, ButtonGroupSeparator, ButtonGroupText } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `group`.
- **Keyboard:** Tab moves through the buttons in order.
- **Notes:** Name the group with `aria-label` when its purpose isn't clear from the buttons.

## Default

Buttons in a group share their edges; a separator or text can sit between them.

```tsx
import { Button, ButtonGroup, ButtonGroupSeparator, ButtonGroupText, Stack } from "@coditas-ai/sunset-ui"

export default function ButtonGroupDefault() {
  return (
    <Stack align="center" gap={4}>
      <ButtonGroup>
        <Button variant="secondary">Archive</Button>
        <Button variant="secondary">Report</Button>
        <Button variant="secondary">Snooze</Button>
      </ButtonGroup>
      <ButtonGroup>
        <ButtonGroupText>Page</ButtonGroupText>
        <Button variant="secondary">Previous</Button>
        <ButtonGroupSeparator />
        <Button variant="secondary">Next</Button>
      </ButtonGroup>
      <ButtonGroup orientation="vertical">
        <Button variant="secondary">Top</Button>
        <Button variant="secondary">Bottom</Button>
      </ButtonGroup>
    </Stack>
  )
}
```

#### ButtonGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `orientation?` | `"horizontal" \| "vertical"` | `"horizontal"` | `horizontal` joins the children into a row with a pill-shaped outline; `vertical` stacks them into a column with 16px outer corners. Inner borders and corners are removed so they read as one control. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ButtonGroupSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| `decorative?` | `boolean` | — | Whether or not the component is purely decorative. When true, accessibility-related attributes are updated so that that the rendered element is removed from the accessibility tree. |
| `orientation?` | `"horizontal" \| "vertical"` | — | Either `vertical` or `horizontal`. Defaults to `horizontal`. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ButtonGroupText

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Add menu

A pattern, not a component: a primary medium group of `[Add][chevron]` with a DropdownMenu aligned to the end. The chevron is the menu's trigger; the Add button opens the same menu through a controlled `open`, so either segment opens it. A `ButtonGroupSeparator` between primary segments is white at 20%.

```tsx
"use client"

import { useState } from "react"
import { CaretDownIcon } from "@phosphor-icons/react/ssr"
import { Button, ButtonGroup, ButtonGroupSeparator, DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuTrigger } from "@coditas-ai/sunset-ui"

export default function ButtonGroupAddMenu() {
  const [open, setOpen] = useState(false)
  return (
    <DropdownMenu open={open} onOpenChange={setOpen}>
      <ButtonGroup>
        <Button size="medium" onClick={() => setOpen(true)}>Add</Button>
        <ButtonGroupSeparator />
        <DropdownMenuTrigger>
          <Button size="medium" aria-label="More ways to add">
            <CaretDownIcon />
          </Button>
        </DropdownMenuTrigger>
      </ButtonGroup>
      <DropdownMenuContent align="end">
        <DropdownMenuItem>Contact</DropdownMenuItem>
        <DropdownMenuItem>Company</DropdownMenuItem>
        <DropdownMenuItem>Deal</DropdownMenuItem>
      </DropdownMenuContent>
    </DropdownMenu>
  )
}
```
