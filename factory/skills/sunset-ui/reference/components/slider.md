---
name: components/slider.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/slider.md.

# Slider

Picks a value, or a range, by dragging along a track.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Slider } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `slider` per thumb (`aria-valuenow`, `aria-valuemin`, `aria-valuemax`).
- **Keyboard:** Tab reaches each thumb; arrows step; PageUp/PageDown step by 10; Home/End jump to the ends.
- **Notes:** Its `aria-label` names each thumb (", minimum"/", maximum" on a range).

## Default

One thumb per value; the keyboard moves them too.

```tsx
import { Slider, Stack } from "@coditas-ai/sunset-ui"

export default function SliderDefault() {
  return (
    <Stack gap={6}>
      <Slider defaultValue={[40]} max={100} step={1} aria-label="Volume" />
      <Slider defaultValue={[20, 80]} max={100} step={5} aria-label="Price range" />
    </Stack>
  )
}
```

#### Slider

| Prop | Type | Default | Description |
|---|---|---|---|
| `defaultValue?` | `number[]` | — | — |
| `dir?` | `Direction` | — | — |
| `disabled?` | `boolean` | — | — |
| `form?` | `string` | — | — |
| `inverted?` | `boolean` | — | — |
| `max?` | `number` | — | — |
| `min?` | `number` | — | — |
| `minStepsBetweenThumbs?` | `number` | — | — |
| `name?` | `string` | — | — |
| `onValueChange?` | `(value: number[]) => void` | — | — |
| `onValueCommit?` | `(value: number[]) => void` | — | — |
| `orientation?` | `"horizontal" \| "vertical"` | — | — |
| `step?` | `number` | — | — |
| `value?` | `number[]` | — | — |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
