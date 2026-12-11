---
name: components/input-group.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/input-group.md.

# InputGroup

An input or textarea with icons, text or buttons attached inside its border.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { InputGroup, InputGroupAddon, InputGroupButton, InputGroupInput, InputGroupText, InputGroupTextarea } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `group` around a `textbox`; addon buttons are separate buttons.
- **Keyboard:** Tab reaches the input, then each addon button.
- **Notes:** Give it a visible label (Label or Field) or `aria-label`. Field ties the label, description and error to it; an error sets `aria-invalid` and is read with the field.

## Default

Addons sit at the start, the end, or above and below the field.

```tsx
import {
  EnvelopeSimpleIcon,
  MagnifyingGlassIcon,
  PaperPlaneRightIcon,
} from "@phosphor-icons/react/ssr"
import { InputGroup, InputGroupAddon, InputGroupButton, InputGroupInput, InputGroupText, InputGroupTextarea, Kbd, Stack } from "@coditas-ai/sunset-ui"

export default function InputGroupDefault() {
  return (
    <Stack gap={3}>
      <InputGroup>
        <InputGroupAddon><MagnifyingGlassIcon weight="duotone" /></InputGroupAddon>
        <InputGroupInput placeholder="Search…" aria-label="Search" />
        <InputGroupAddon align="inline-end"><Kbd>⌘K</Kbd></InputGroupAddon>
      </InputGroup>
      <InputGroup>
        <InputGroupAddon><EnvelopeSimpleIcon weight="duotone" /></InputGroupAddon>
        <InputGroupInput placeholder="you@example.com" aria-label="Email" />
        <InputGroupAddon align="inline-end">
          <InputGroupButton size="icon-xs" aria-label="Send"><PaperPlaneRightIcon weight="duotone" /></InputGroupButton>
        </InputGroupAddon>
      </InputGroup>
      <InputGroup>
        <InputGroupAddon><InputGroupText>https://</InputGroupText></InputGroupAddon>
        <InputGroupInput placeholder="example.com" aria-label="Website" />
      </InputGroup>
      <InputGroup>
        <InputGroupTextarea placeholder="Write a message…" aria-label="Message" />
        <InputGroupAddon align="block-end">
          <InputGroupButton size="sm">Send</InputGroupButton>
        </InputGroupAddon>
      </InputGroup>
    </Stack>
  )
}
```

#### InputGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `variant?` | `"default" \| "filled"` | `"default"` | `filled`: a muted fill and no border until focus, when the border turns primary (no ring). For a search or a composer on a card. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InputGroupAddon

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"block-end" \| "block-start" \| "inline-end" \| "inline-start"` | `"inline-start"` | Where the addon sits: `inline-start` / `inline-end` before or after the input on the same line; `block-start` / `block-end` as a full-width row above or below it (the group grows to a column). Clicking the addon outside a button focuses the input. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InputGroupButton

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"icon-sm" \| "icon-xs" \| "sm" \| "xs"` | `"xs"` | Size inside the group: `xs` a 24px-tall text button, `sm` 28px, `icon-xs` a 24px square, `icon-sm` a 32px square. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "secondary"` | `"ghost"` | Visual style, as for Button's `variant`. |
| … | | | Plus 290 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InputGroupInput

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"center" \| "start"` | `"start"` | `center` centres the text, for a short code or a quantity. |
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | An icon inside the field before the text, such as a search glass. Decorative: hidden from screen readers. |
| `iconEnd?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | An icon inside the field after the text. Decorative: hidden from screen readers. |
| `mono?` | `boolean` | `false` | The code font, for IDs, keys and codes. |
| `success?` | `boolean` | `false` | A green border once the value is checked and accepted (an error uses `aria-invalid`). |
| `variant?` | `"default" \| "quiet"` | `"default"` | "default" has a visible border; "quiet" has no border or fill until hover or focus, e.g. for an editable table cell. |
| … | | | Plus 307 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InputGroupText

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InputGroupTextarea

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 292 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Filled

`variant="filled"` has a muted fill and no border; on focus the border turns primary, with no ring. For a search or a composer on a card.

```tsx
import { MagnifyingGlassIcon } from "@phosphor-icons/react"
import { InputGroup, InputGroupAddon, InputGroupInput } from "@coditas-ai/sunset-ui"

export default function InputGroupFilled() {
  return (
    <InputGroup variant="filled">
      <InputGroupAddon align="inline-start">
        <MagnifyingGlassIcon />
      </InputGroupAddon>
      <InputGroupInput aria-label="Search sections" placeholder="Search sections" />
    </InputGroup>
  )
}
```
