---
name: components/switch.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/switch.md.

# Switch

An on/off control that takes effect immediately.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Switch } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `switch` (`aria-checked`).
- **Keyboard:** Tab reaches it; Space toggles.
- **Notes:** Label it with Label or `aria-label`.

## Default

Two sizes; `defaultChecked` sets the starting state.

```tsx
import { Label, Switch, Stack } from "@coditas-ai/sunset-ui"

export default function SwitchDefault() {
  return (
    <Stack gap={3}>
      <Stack direction="row" align="center" gap={2}>
        <Switch id="airplane" />
        <Label htmlFor="airplane">Airplane mode</Label>
      </Stack>
      <Stack direction="row" align="center" gap={2}>
        <Switch id="small" size="sm" defaultChecked />
        <Label htmlFor="small">Small, on</Label>
      </Stack>
    </Stack>
  )
}
```

#### Switch

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"default" \| "sm"` | `"default"` | Track size: `default` 32×18px with a 16px thumb, `sm` 24×14px with a 12px thumb. |
| `checked?` | `boolean` | — | — |
| `defaultChecked?` | `boolean` | — | — |
| `onCheckedChange?` | `(checked: boolean) => void` | — | — |
| `required?` | `boolean` | — | — |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Controlled

Pass `checked` together with `onCheckedChange`. Setting the value without its handler freezes the control: clicking it does nothing. The same holds for every controlled prop in Sunset (`value`/`onValueChange`, `open`/`onOpenChange`, …).

```tsx
"use client"

import * as React from "react"
import { Label, Switch, Stack } from "@coditas-ai/sunset-ui"

export default function SwitchControlled() {
  const [on, setOn] = React.useState(false)
  return (
    <Stack gap={3}>
      <Stack direction="row" align="center" gap={2}>
        <Switch id="switch-controlled" checked={on} onCheckedChange={setOn} />
        <Label htmlFor="switch-controlled">Controlled: {on ? "on" : "off"}</Label>
      </Stack>
      <Stack direction="row" align="center" gap={2}>
        {/* checked without onCheckedChange: clicking does nothing */}
        <Switch id="switch-frozen" checked={false} />
        <Label htmlFor="switch-frozen">Frozen: value set, no handler</Label>
      </Stack>
    </Stack>
  )
}
```
