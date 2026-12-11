---
name: components/native-select.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/native-select.md.

# NativeSelect

The browser's own select, styled to match.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { NativeSelect, NativeSelectOptGroup, NativeSelectOption } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** The browser's own `select`.
- **Keyboard:** Tab reaches it; type to edit.
- **Notes:** Give it a visible label (Label or Field) or `aria-label`. Field ties the label, description and error to it; an error sets `aria-invalid` and is read with the field.

## Default

Uses the platform picker, which suits mobile.

```tsx
import { NativeSelect, NativeSelectOptGroup, NativeSelectOption, Stack } from "@coditas-ai/sunset-ui"

export default function NativeSelectDefault() {
  return (
    <Stack gap={3}>
      <NativeSelect aria-label="Country" defaultValue="">
        <NativeSelectOption value="" disabled>
          Choose a country
        </NativeSelectOption>
        <NativeSelectOptGroup label="Europe">
          <NativeSelectOption value="fr">France</NativeSelectOption>
          <NativeSelectOption value="de">Germany</NativeSelectOption>
        </NativeSelectOptGroup>
        <NativeSelectOptGroup label="Asia">
          <NativeSelectOption value="in">India</NativeSelectOption>
        </NativeSelectOptGroup>
      </NativeSelect>
      <NativeSelect aria-label="Small">
        <NativeSelectOption value="a">Small</NativeSelectOption>
      </NativeSelect>
    </Stack>
  )
}
```

#### NativeSelect

| Prop | Type | Default | Description |
|---|---|---|---|
| `fullWidth?` | `boolean` | `false` | Fill the width of the parent instead of fitting the content. |
| … | | | Plus 285 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### NativeSelectOptGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 280 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### NativeSelectOption

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 282 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Full width

`fullWidth` fills the width of the parent instead of fitting the content.

```tsx
import { NativeSelect, NativeSelectOption, Stack } from "@coditas-ai/sunset-ui"

export default function NativeSelectFullWidth() {
  return (
    <Stack gap={3}>
      <NativeSelect aria-label="Fits its content">
        <NativeSelectOption>Fits its content</NativeSelectOption>
      </NativeSelect>
      <NativeSelect fullWidth aria-label="Full width">
        <NativeSelectOption>fullWidth: fills the container</NativeSelectOption>
      </NativeSelect>
    </Stack>
  )
}
```
