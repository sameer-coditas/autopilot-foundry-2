---
name: components/color-swatch.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/color-swatch.md.

# ColorSwatch

A row of round colour swatches to pick one.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ColorSwatch, ColorSwatchGroup } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `ColorSwatch` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `radiogroup` of `radio`s, each named by its `label` (also its tooltip).
- **Keyboard:** Tab enters at the chosen colour; arrow keys move and pick.
- **Notes:** Name the group (`aria-label` or a FieldSet legend). The chosen swatch shows a ring and a check, not only its colour.

## Default

ColorSwatchGroup is a radio group: `value` and `onValueChange` (or `defaultValue`), `size` `md` (28px) or `sm` (20px). Each ColorSwatch takes a `value`, a `color` (any CSS colour) and a `label`, its name in the tooltip and for screen readers. The chosen one has a ring and a check mark.

```tsx
import { ColorSwatch, ColorSwatchGroup, Stack } from "@coditas-ai/sunset-ui"

const COLOURS = [
  { value: "blue", color: "#4A93FF", label: "Ocean blue" },
  { value: "green", color: "#2E9E6A", label: "Fern green" },
  { value: "amber", color: "#E8A33D", label: "Amber" },
  { value: "rose", color: "#D9577A", label: "Rose" },
  { value: "slate", color: "#5B6577", label: "Slate" },
  { value: "paper", color: "#FAFAF7", label: "Paper" },
]

export default function ColorSwatchDefault() {
  return (
    <Stack gap={3}>
      <ColorSwatchGroup aria-label="Cover colour" defaultValue="blue">
        {COLOURS.map((c) => <ColorSwatch key={c.value} value={c.value} color={c.color} label={c.label} />)}
      </ColorSwatchGroup>
      <ColorSwatchGroup aria-label="Label colour" defaultValue="rose" size="sm">
        {COLOURS.map((c) => <ColorSwatch key={c.value} value={c.value} color={c.color} label={c.label} />)}
      </ColorSwatchGroup>
    </Stack>
  )
}
```

#### ColorSwatch

One colour in a ColorSwatchGroup: a round swatch, with a check mark when it is chosen and its name in a tooltip.

| Prop | Type | Default | Description |
|---|---|---|---|
| `color` | `string` | — | Any CSS colour: `"#4A93FF"`, `"var(--sunset-chart-2)"`. |
| `label` | `string` | — | The colour's name, for the tooltip and screen readers ("Ocean blue"). |
| `checked?` | `boolean` | — | — |
| `required?` | `boolean` | — | — |
| `value` | `string` | — | — |
| … | | | Plus 284 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ColorSwatchGroup

A row of colour swatches to pick one: a cover colour, a label colour, a theme accent. A radio group: Tab enters at the chosen colour, the arrow keys move between them and pick.

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"md" \| "sm"` | `"md"` | `sm` 20px swatches, `md` 28px. |
| `defaultValue?` | `string` | — | — |
| `dir?` | `Direction` | — | — |
| `disabled?` | `boolean` | — | — |
| `form?` | `string` | — | — |
| `loop?` | `boolean` | — | — |
| `name?` | `string` | — | — |
| `onValueChange?` | `(value: string) => void` | — | — |
| `orientation?` | `"horizontal" \| "vertical"` | — | — |
| `required?` | `boolean` | — | — |
| `value?` | `string` | — | — |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
