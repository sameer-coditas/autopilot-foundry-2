---
name: components/toggle.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/toggle.md.

# Toggle

A button that stays pressed or unpressed.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Toggle } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `button` with `aria-pressed`.
- **Keyboard:** Tab reaches it; Enter or Space activates it.
- **Notes:** An icon-only one needs `aria-label`.

## Default

Pressing switches it on and off; `pressed` and `onPressedChange` control it.

```tsx
import { TextBIcon, TextItalicIcon, TextUnderlineIcon } from "@phosphor-icons/react/ssr"
import { Toggle, Stack } from "@coditas-ai/sunset-ui"

export default function ToggleDefault() {
  return (
    <Stack direction="row" align="center" gap={2}>
      <Toggle aria-label="Bold" defaultPressed>
        <TextBIcon weight="duotone" />
      </Toggle>
      <Toggle aria-label="Italic" variant="outline">
        <TextItalicIcon weight="duotone" />
      </Toggle>
      <Toggle aria-label="Underline" size="sm">
        <TextUnderlineIcon weight="duotone" />
      </Toggle>
      <Toggle size="lg">With text</Toggle>
    </Stack>
  )
}
```

#### Toggle

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"default" \| "lg" \| "sm"` | `"default"` | Height: `sm` 28px, `default` 32px, `lg` 36px. |
| `variant?` | `"default" \| "outline"` | `"default"` | `default` has no border; `outline` adds a border. Both fill with a light primary tint when pressed. |
| `defaultPressed?` | `boolean` | — | The state of the toggle when initially rendered. Use `defaultPressed` if you do not need to control the state of the toggle. |
| `onPressedChange?` | `(pressed: boolean) => void` | — | The callback that fires when the state of the toggle changes. |
| `pressed?` | `boolean` | — | The controlled state of the toggle. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
