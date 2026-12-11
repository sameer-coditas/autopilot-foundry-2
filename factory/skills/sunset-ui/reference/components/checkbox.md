---
name: components/checkbox.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/checkbox.md.

# Checkbox

A box that is checked, unchecked or indeterminate.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Checkbox } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `checkbox` (`aria-checked` true, false or mixed).
- **Keyboard:** Tab reaches it; Space toggles.
- **Notes:** Label it with Label or `aria-label`.

## Default

`checked` and `onCheckedChange` control it.

```tsx
import { Checkbox, Label, Stack } from "@coditas-ai/sunset-ui"

export default function CheckboxDefault() {
  return (
    <Stack gap={3}>
      <Stack direction="row" align="center" gap={2}>
        <Checkbox id="c1" />
        <Label htmlFor="c1">Unchecked</Label>
      </Stack>
      <Stack direction="row" align="center" gap={2}>
        <Checkbox id="c2" defaultChecked />
        <Label htmlFor="c2">Checked</Label>
      </Stack>
      <Stack direction="row" align="center" gap={2}>
        <Checkbox id="c3" defaultChecked="indeterminate" />
        <Label htmlFor="c3">Indeterminate</Label>
      </Stack>
      <Stack direction="row" align="center" gap={2}>
        <Checkbox id="c4" disabled />
        <Label htmlFor="c4">Disabled</Label>
      </Stack>
    </Stack>
  )
}
```

#### Checkbox

| Prop | Type | Default | Description |
|---|---|---|---|
| `checked?` | `CheckedState` | — | — |
| `defaultChecked?` | `CheckedState` | — | — |
| `onCheckedChange?` | `(checked: CheckedState) => void` | — | — |
| `required?` | `boolean` | — | — |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
