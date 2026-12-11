---
name: components/item.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/item.md.

# Item

A row with media, a title, a description and actions.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Item, ItemActions, ItemContent, ItemDescription, ItemFooter, ItemGroup, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content, or a link with `href`.
- **Keyboard:** A link Item: Tab and Enter.

## Default

For lists of settings, files or people; with `href` the whole row is a link.

```tsx
import { CaretRightIcon, FileIcon } from "@phosphor-icons/react/ssr"
import { Button, Item, ItemActions, ItemContent, ItemDescription, ItemGroup, ItemMedia, ItemSeparator, ItemTitle } from "@coditas-ai/sunset-ui"

export default function ItemDefault() {
  return (
    <ItemGroup>
      <Item variant="outline">
        <ItemMedia variant="icon"><FileIcon weight="duotone" /></ItemMedia>
        <ItemContent>
          <ItemTitle>Quarterly report</ItemTitle>
          <ItemDescription>PDF, 2.4 MB</ItemDescription>
        </ItemContent>
        <ItemActions>
          <Button variant="secondary" size="small">Open</Button>
        </ItemActions>
      </Item>
      <ItemSeparator />
      <Item href="#settings" size="sm">
        <ItemContent>
          <ItemTitle>A whole row as a link</ItemTitle>
        </ItemContent>
        <ItemActions><CaretRightIcon /></ItemActions>
      </Item>
    </ItemGroup>
  )
}
```

#### Item

| Prop | Type | Default | Description |
|---|---|---|---|
| `hoverFill?` | `boolean` | `true` | A link Item, or one with `onClick`, fills with the accent colour on hover. `false` switches that off. |
| `href?` | `string` | — | Render an `<a>` instead of a `<div>`, e.g. for a clickable Item. |
| `nowrap?` | `boolean` | `false` | Keeps the actions on the text's line however narrow the row: the title and description cut to one line with an ellipsis instead of the actions dropping under them. |
| `selected?` | `boolean` | `false` | Marks the Item as the chosen one in a list: it keeps the accent fill. |
| `size?` | `"default" \| "sm" \| "xs"` | `"default"` | Density: `default` (10px top/bottom and 12px side padding, 10px gap, 40px image media, 16px between items in an ItemGroup); `sm` (8px top/bottom and 12px side padding, 8px gap, 32px media, 10px between items); `xs` (8px top/bottom and 10px side padding, 8px gap, 24px media, 12px text, 8px between items). |
| `target?` | `string` | — | Where to open the link (e.g. `"_blank"`). Only meaningful together with `href`. |
| `variant?` | `"dashed" \| "default" \| "muted" \| "outline"` | `"default"` | `default` has no border; `outline` adds a border; `muted` adds a faint grey background; `dashed` a dashed border on the muted fill (a slot to fill). |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ItemActions

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ItemContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ItemDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| `lines?` | `1 \| 2 \| "all"` | `2` | Lines shown before an ellipsis: `1`, `2`, or `"all"` for no cut. In a `nowrap` Item it is always 1. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ItemFooter

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ItemGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `gap?` | `"none"` | — | `none` removes the space between items. Default: follows the items' size (16px, 10px for `sm`, 8px for `xs`). |
| `label?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A small uppercase heading above the list, such as a day ("Today · 30 Apr") or a group of settings. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ItemHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ItemMedia

| Prop | Type | Default | Description |
|---|---|---|---|
| `tone?` | `"destructive" \| "muted" \| "primary" \| "success" \| "warning"` | — | With `variant="icon"`: puts the icon in a 32px rounded chip in these colours, `muted`, `primary`, `success`, `warning` or `destructive`, as EmptyMedia's tone. Default: none (the icon alone, in the text colour). |
| `variant?` | `"default" \| "icon" \| "image"` | `"default"` | `default` shows the media as is; `icon` sizes a child icon to 16px; `image` crops a child `<img>` into a square that follows the Item's size (40px, 32px `sm`, 24px `xs`). |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ItemSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| `decorative?` | `boolean` | — | Whether or not the component is purely decorative. When true, accessibility-related attributes are updated so that that the rendered element is removed from the accessibility tree. |
| `orientation?` | `"horizontal" \| "vertical"` | — | Either `vertical` or `horizontal`. Defaults to `horizontal`. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ItemTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Gap and hover fill

`gap="none"` on ItemGroup removes the space between rows. `hoverFill={false}` on an Item switches off the fill a link row gets on hover.

```tsx
import { Item, ItemContent, ItemDescription, ItemGroup, ItemTitle } from "@coditas-ai/sunset-ui"

export default function ItemRuled() {
  return (
    <ItemGroup gap="none">
    <Item href="#a" hoverFill={false}>
      <ItemContent><ItemTitle>No gap, no hover fill</ItemTitle><ItemDescription>gap=&quot;none&quot; on the group; hoverFill={"{false}"} on the Item.</ItemDescription></ItemContent>
    </Item>
    <Item href="#b" hoverFill={false}>
      <ItemContent><ItemTitle>Second row</ItemTitle><ItemDescription>The rows touch.</ItemDescription></ItemContent>
    </Item>
    <Item href="#c">
      <ItemContent><ItemTitle>Hover fill on (default)</ItemTitle><ItemDescription>Hover this row.</ItemDescription></ItemContent>
    </Item>
  </ItemGroup>
  )
}
```

## Group label

`label` on ItemGroup puts a small uppercase heading 16px above the list, such as a day or a group of settings. `ItemSeparator` draws a line between rows.

```tsx
import { ItemGroup, ItemSeparator, ListRow } from "@coditas-ai/sunset-ui"

export default function ItemLabel() {
  return (
    <ItemGroup label="Yesterday · 29 Apr">
      <ListRow title="Greenleaf Market" meta="Groceries · Credit card · 18:40" trailing="−$86.40" />
      <ItemSeparator />
      <ListRow title="Studio Nine, invoice no. 114" meta="Freelance · Checking · 11:05" trailing="+$950.00" />
    </ItemGroup>
  )
}
```

## Selected

An Item with `onClick` fills on hover like a link row, and can be focused and pressed with Enter or Space. `selected` keeps the fill on the chosen one.

```tsx
"use client"

import { useState } from "react"
import { Item, ItemContent, ItemDescription, ItemGroup, ItemTitle } from "@coditas-ai/sunset-ui"

const rows = ["Inbox", "Drafts", "Sent"]

export default function ItemSelected() {
  const [selected, setSelected] = useState("Inbox")
  return (
    <ItemGroup gap="none">
      {rows.map((row) => (
        <Item key={row} size="sm" selected={selected === row} onClick={() => setSelected(row)}>
          <ItemContent>
            <ItemTitle>{row}</ItemTitle>
            <ItemDescription>{selected === row ? "Selected" : "Click to select"}</ItemDescription>
          </ItemContent>
        </Item>
      ))}
    </ItemGroup>
  )
}
```

## One line, dashed and toned icons

`nowrap` keeps the actions on the text's line however narrow the row; the title and description cut to one line instead. `variant="dashed"` draws a dashed border on the muted fill, for a slot to fill. `tone` on an icon ItemMedia puts the icon in a 32px chip in `muted`, `primary`, `success`, `warning` or `destructive` colours. `lines` on ItemDescription is `1`, `2` (the default) or `"all"`.

```tsx
import { ImageIcon, CheckCircleIcon, TrashIcon } from "@phosphor-icons/react/ssr"
import { Button, Item, ItemActions, ItemContent, ItemDescription, ItemMedia, ItemTitle, Stack } from "@coditas-ai/sunset-ui"

export default function ItemNowrap() {
  return (
    <Stack gap={2}>
      <Item nowrap variant="dashed" size="xs">
        <ItemMedia variant="icon"><ImageIcon /></ItemMedia>
        <ItemContent>
          <ItemTitle>background-hero-final-version-2.png</ItemTitle>
        </ItemContent>
        <ItemActions>
          <Button variant="ghost" size="xsmall" square aria-label="Remove background image"><TrashIcon /></Button>
        </ItemActions>
      </Item>
      <Item nowrap variant="outline" size="sm">
        <ItemMedia variant="icon" tone="success"><CheckCircleIcon weight="duotone" /></ItemMedia>
        <ItemContent>
          <ItemTitle>Sources checked</ItemTitle>
          <ItemDescription>Every figure in the draft has a source, and every source opens.</ItemDescription>
        </ItemContent>
        <ItemActions>
          <Button variant="secondary" size="small">View</Button>
        </ItemActions>
      </Item>
    </Stack>
  )
}
```
