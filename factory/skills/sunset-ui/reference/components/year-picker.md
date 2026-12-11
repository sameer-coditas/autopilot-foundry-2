---
name: components/year-picker.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/year-picker.md.

# YearPicker

A field that opens a grid of 12 years to pick one.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { YearPicker } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `YearPicker` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** A trigger `button` (named by its label and value) and a dialog with 12 year buttons and named previous/next buttons.
- **Keyboard:** Enter opens; Tab moves through the years; Enter picks; Escape closes and returns focus.

## Default

`value` is a number such as `2024`, with `onValueChange` (or `defaultValue`). The grid opens on the page with the picked year, or this year, which is outlined; the arrows page back and forward by 12. `minYear` and `maxYear` disable the years outside them, and `clearable` adds an × that clears the value (`onValueChange` gets `undefined`). The field is the same as DatePicker's.

```tsx
import { YearPicker, Stack } from "@coditas-ai/sunset-ui"

export default function YearPickerDefault() {
  return (
    <Stack align="center" gap={3}>
      <YearPicker aria-label="Release year" placeholder="All years" />
      <YearPicker defaultValue={2024} minYear={2000} maxYear={2030} clearable aria-label="Release year, from 2000 to 2030" />
    </Stack>
  )
}
```

#### YearPicker

A field that opens a grid of 12 years to pick one, paged with previous and next buttons.

| Prop | Type | Default | Description |
|---|---|---|---|
| `clearable?` | `boolean` | `false` | An × in the trigger that clears the picked year. |
| `defaultValue?` | `number` | `none` | The year a picker starts with when `value` isn't set. |
| `fullWidth?` | `boolean` | `false` | Stretch the trigger to fill the width of its container. |
| `maxYear?` | `number` | `none` | Latest year that can be picked; later years are disabled. |
| `minYear?` | `number` | `none` | Earliest year that can be picked; earlier years are disabled. |
| `onValueChange?` | `(year: number \| undefined) => void` | — | Called with the picked year, or `undefined` when it is cleared. |
| `placeholder?` | `string` | `"Pick a year"` | Text shown while no year is picked. |
| `value?` | `number` | — | The picked year, such as `2024`, for a controlled picker. |
| … | | | Plus 283 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
