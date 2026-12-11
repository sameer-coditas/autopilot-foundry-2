---
name: components/text.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/text.md.

# Text

Text on the type scale, inline code, and a value to copy.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { CopyableText, InlineCode, Text } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Text: a `span`, `p` or `div`; InlineCode a `code` element; CopyableText a `code` element and a button.
- **Keyboard:** CopyableText: Tab reaches the copy button; Enter or Space copies.
- **Notes:** The copy button's name is `label` ("Copy invoice ID"); it changes to "Copied" after copying. A truncated value keeps its full text for screen readers.

## Default

`Text` sets a run of text on the type scale: `size` `md` (14px), `sm` (12px) or `xs` (11px), `tone="muted"` for hints and metadata, `truncate` for one line with an ellipsis (the full text on hover). `as` makes it a `p` or a `div`.

```tsx
import { Stack, Text } from "@coditas-ai/sunset-ui"

export default function TextDefault() {
  return (
    <Stack gap={2}>
      <Text as="p">Body text, 14px, for a paragraph inside a card.</Text>
      <Text as="p" size="sm" tone="muted">A hint under a value, 12px and muted.</Text>
      <Text size="xs" tone="muted">Updated 2 hours ago</Text>
      <Text as="div" truncate>A long file name that doesn't fit on one line.pdf</Text>
    </Stack>
  )
}
```

#### CopyableText

A value to copy, such as an ID, a path or a key, in the code font with a copy button after it. A long value is cut with an ellipsis and shows in full on hover; the button always copies all of it.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | `"Copy"` | The copy button's accessible name, such as "Copy invoice ID". It says "Copied" for a moment after copying. |
| `value` | `string` | — | The text shown and copied. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InlineCode

A short piece of code inside a sentence: a prop name, a path, a command. For a block of code, use CodeBlock.

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### Text

A run of text on the type scale: body (14px), `sm` (12px) or `xs` (11px), in the text or the muted colour. For a hint, a caption, a timestamp or a count beside other content; headings come from the components that own them.

| Prop | Type | Default | Description |
|---|---|---|---|
| `as?` | `"div" \| "p" \| "span"` | `"span"` | The element: `span` inline, `p` a paragraph, `div` a block. |
| `size?` | `"md" \| "sm" \| "xs"` | `"md"` | `md` 14px (body), `sm` 12px, `xs` 11px (caption). |
| `tone?` | `"default" \| "muted"` | `"default"` | `muted` is the secondary text colour, for hints and metadata. |
| `truncate?` | `boolean` | `false` | One line, cut with an ellipsis; the full text shows on hover. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Inline code and copyable values

`InlineCode` sets a prop name, a path or a command inside a sentence. `CopyableText` shows an ID, a path or a key in the code font with a copy button; `label` names the button ("Copy invoice ID"), which says "Copied" for a moment after.

```tsx
import { CopyableText, Stack, Text, InlineCode } from "@coditas-ai/sunset-ui"

export default function TextCode() {
  return (
    <Stack gap={3}>
      <Text as="p">
        Run <InlineCode>npm run build</InlineCode> before you publish.
      </Text>
      <CopyableText value="inv_01HZX9K4M2PQ" label="Copy invoice ID" />
      <CopyableText value="/projects/coditas/reports/2026/q4-summary.pdf" label="Copy path" />
    </Stack>
  )
}
```
