---
name: components/textarea.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/textarea.md.

# Textarea

A multi-line text field that grows with its content.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Textarea } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `textbox` with `aria-multiline`.
- **Keyboard:** Tab reaches it; type to edit.
- **Notes:** Give it a visible label (Label or Field) or `aria-label`. Field ties the label, description and error to it; an error sets `aria-invalid` and is read with the field.

## Default

Takes every native textarea attribute.

```tsx
import { Label, Textarea, Stack } from "@coditas-ai/sunset-ui"

export default function TextareaDefault() {
  return (
    <Stack gap={2}>
      <Label htmlFor="bio">Bio</Label>
      <Textarea id="bio" placeholder="Tell us about yourself. It grows as you type." />
    </Stack>
  )
}
```

#### Textarea

| Prop | Type | Default | Description |
|---|---|---|---|
| `counter?` | `boolean` | `false` | Shows the character count under the field, against `maxLength` when set ("120 / 280"). |
| `maxHeight?` | `string \| number` | — | The tallest it grows with its text (number = px, or any CSS length); past that it scrolls. Default: none (it keeps growing). |
| … | | | Plus 292 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Counter and height cap

`counter` shows the character count under the field, against `maxLength` when it is set ("120 / 280"), in red once it is full. `maxHeight` (a number in px, or any CSS length) stops the field growing; past it the text scrolls.

```tsx
import { Field, FieldLabel, Textarea } from "@coditas-ai/sunset-ui"

export default function TextareaCounter() {
  return (
    <Field>
      <FieldLabel htmlFor="ta-summary">Summary</FieldLabel>
      <Textarea
        id="ta-summary"
        counter
        maxLength={280}
        maxHeight={120}
        defaultValue="Revenue grew 18% on the quarter, led by the enterprise plan. Churn held at 2%."
      />
    </Field>
  )
}
```
