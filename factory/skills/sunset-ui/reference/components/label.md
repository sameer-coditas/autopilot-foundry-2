---
name: components/label.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/label.md.

# Label

A caption for a form control.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Label } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `label`, tied to its control by `htmlFor`.
- **Keyboard:** None; clicking it focuses its control.

## Default

Clicking it focuses its control.

```tsx
import { Checkbox, Label, Stack } from "@coditas-ai/sunset-ui"

export default function LabelDefault() {
  return (
    <Stack direction="row" align="center" gap={2}>
      <Checkbox id="terms" />
      <Label htmlFor="terms">Accept the terms</Label>
    </Stack>
  )
}
```

#### Label

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 280 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
