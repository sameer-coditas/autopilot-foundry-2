---
name: components/input.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/input.md.

# Input

A single-line text field.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Input, InputProps } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `textbox` (or the input's own type).
- **Keyboard:** Tab reaches it; type to edit.
- **Notes:** Give it a visible label (Label or Field) or `aria-label`. Field ties the label, description and error to it; an error sets `aria-invalid` and is read with the field.

## Default

Takes every native input attribute: `type`, `placeholder`, `disabled`, `aria-invalid` and so on.

```tsx
import { Input, Label, Stack } from "@coditas-ai/sunset-ui"

export default function InputDefault() {
  return (
    <Stack gap={2}>
      <Label htmlFor="email">Email</Label>
      <Input id="email" type="email" placeholder="you@example.com" />
      <Input placeholder="Disabled" disabled aria-label="Disabled" />
      <Input placeholder="Invalid" aria-invalid aria-label="Invalid" />
    </Stack>
  )
}
```

#### Input

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"center" \| "start"` | `"start"` | `center` centres the text, for a short code or a quantity. |
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | An icon inside the field before the text, such as a search glass. Decorative: hidden from screen readers. |
| `iconEnd?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | An icon inside the field after the text. Decorative: hidden from screen readers. |
| `mono?` | `boolean` | `false` | The code font, for IDs, keys and codes. |
| `success?` | `boolean` | `false` | A green border once the value is checked and accepted (an error uses `aria-invalid`). |
| `variant?` | `"default" \| "quiet"` | `"default"` | "default" has a visible border; "quiet" has no border or fill until hover or focus, e.g. for an editable table cell. |
| … | | | Plus 307 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InputProps

```ts
Omit<Sealed<DetailedHTMLProps<InputHTMLAttributes<HTMLInputElement>, HTMLInputElement>>, "size"> & { variant?: "default" | "quiet" | undefined; success?: boolean | undefined; align?: "center" | "start" | undefined; mono?: boolean | undefined; icon?: ReactNode; iconEnd?: ReactNode; }
```

## Quiet

`variant="quiet"` has no border or fill until you hover or focus it. For editable table cells, where a bordered field in every cell is too heavy.

```tsx
import { Input, Stack } from "@coditas-ai/sunset-ui"

export default function InputQuiet() {
  return (
    <Stack gap={2}>
      <Input variant="quiet" defaultValue="Ada Lovelace" aria-label="Name" />
      <Input variant="quiet" defaultValue="Engineer" aria-label="Role" />
    </Stack>
  )
}
```

## Success, icons, code and numbers

`success` gives a green border once the value is checked and accepted (an error uses `aria-invalid`). `icon` and `iconEnd` put a decorative icon inside the field. `mono` sets the code font and `align="center"` centres the text, for a code or a quantity. A `type="number"` field has no spin buttons (the arrow keys still step it), and the mouse wheel doesn't change a focused value.

```tsx
import { CheckCircleIcon, MagnifyingGlassIcon } from "@phosphor-icons/react"
import { Field, FieldGroup, FieldLabel, Input } from "@coditas-ai/sunset-ui"

export default function InputStates() {
  return (
    <FieldGroup>
      <Field>
        <FieldLabel htmlFor="st-search">Search</FieldLabel>
        <Input id="st-search" icon={<MagnifyingGlassIcon />} placeholder="Search deals" />
      </Field>
      <Field>
        <FieldLabel htmlFor="st-email">Email</FieldLabel>
        <Input id="st-email" success defaultValue="ada@example.com" iconEnd={<CheckCircleIcon weight="fill" />} />
      </Field>
      <Field>
        <FieldLabel htmlFor="st-code">Verification code</FieldLabel>
        <Input id="st-code" mono align="center" defaultValue="4F7-K2Q" />
      </Field>
      <Field>
        <FieldLabel htmlFor="st-seats">Seats</FieldLabel>
        <Input id="st-seats" type="number" defaultValue={12} />
      </Field>
    </FieldGroup>
  )
}
```
