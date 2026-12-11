---
name: components/radio-group.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/radio-group.md.

# RadioGroup

A set of options where exactly one is chosen.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { RadioGroup, RadioGroupItem } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `radiogroup` of `radio`.
- **Keyboard:** Tab enters at the selected item; arrows move and select.
- **Notes:** Name the group (a FieldSet legend or `aria-label`). With `readOnly` the group has `aria-readonly`: arrows still move focus, but the choice doesn't change.

## Default

Arrow keys move between items.

```tsx
import { Label, RadioGroup, RadioGroupItem, Stack } from "@coditas-ai/sunset-ui"

export default function RadioGroupDefault() {
  return (
    <RadioGroup defaultValue="comfortable" aria-label="Density">
      {["default", "comfortable", "compact"].map((v) => (
        <Stack direction="row" align="center" gap={2} key={v}>
          <RadioGroupItem value={v} id={`r-${v}`} />
          <Label htmlFor={`r-${v}`}>{v[0].toUpperCase() + v.slice(1)}</Label>
        </Stack>
      ))}
    </RadioGroup>
  )
}
```

#### RadioGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `readOnly?` | `boolean` | `false` | Shows the choice but doesn't let it change: the options stay focusable and readable (unlike `disabled`), and screen readers hear "read only". |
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

#### RadioGroupItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `checked?` | `boolean` | — | — |
| `required?` | `boolean` | — | — |
| `value` | `string` | — | — |
| … | | | Plus 286 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Read only and cards

`readOnly` shows the choice but doesn't let it change; the options stay focusable and readable, unlike `disabled`, and screen readers hear "read only". For options as cards, wrap each Field (a FieldContent with a FieldTitle and FieldDescription, and the RadioGroupItem) in a FieldLabel: the whole card picks the option.

```tsx
import { Field, FieldContent, FieldDescription, FieldLabel, RadioGroup, RadioGroupItem } from "@coditas-ai/sunset-ui"

export default function RadioGroupReadOnly() {
  return (
    <RadioGroup readOnly defaultValue="monthly" aria-label="Billing">
      <Field orientation="horizontal">
        <RadioGroupItem value="monthly" id="ro-monthly" />
        <FieldContent>
          <FieldLabel htmlFor="ro-monthly">Monthly</FieldLabel>
          <FieldDescription>Billed on the 1st.</FieldDescription>
        </FieldContent>
      </Field>
      <Field orientation="horizontal">
        <RadioGroupItem value="yearly" id="ro-yearly" />
        <FieldContent>
          <FieldLabel htmlFor="ro-yearly">Yearly</FieldLabel>
          <FieldDescription>Two months free.</FieldDescription>
        </FieldContent>
      </Field>
    </RadioGroup>
  )
}
```
