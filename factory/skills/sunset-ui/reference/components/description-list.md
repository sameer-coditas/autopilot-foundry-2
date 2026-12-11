---
name: components/description-list.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/description-list.md.

# DescriptionList

Label and value pairs as a definition list, with a closing total row.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { DescriptionItem, DescriptionList } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `dl` of `dt`/`dd` pairs.
- **Keyboard:** None.

## Default

Each `DescriptionItem` takes a `label` and its value as children. `horizontal` (the default) puts the label in a 160px column beside the value.

```tsx
import { DescriptionItem, DescriptionList } from "@coditas-ai/sunset-ui"

export default function DescriptionListDefault() {
  return (
    <DescriptionList>
      <DescriptionItem label="Client">Northwind Traders</DescriptionItem>
      <DescriptionItem label="Owner">Priya Shah</DescriptionItem>
      <DescriptionItem label="Start date">3 March 2026</DescriptionItem>
      <DescriptionItem label="Status">In progress</DescriptionItem>
    </DescriptionList>
  )
}
```

#### DescriptionItem

One label and its value. The label is the `label` prop, the value is the children.

| Prop | Type | Default | Description |
|---|---|---|---|
| `children` | `ReactNode` | — | The value. |
| `label` | `ReactNode` | — | What the value is. Muted, in the label column. |
| `muted?` | `boolean` | `false` | Sets the value in the muted colour, for an empty or secondary value ("Not set"). |
| `summary?` | `boolean` | `false` | Makes this the closing row, such as a total: a line above it and the label and value in bold. Put it last. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DescriptionList

Label and value pairs as a `<dl>`: an order's details, a record's fields. Fill it with `DescriptionItem`s.

| Prop | Type | Default | Description |
|---|---|---|---|
| `columns?` | `1 \| 2 \| 3` | `1` | Items side by side in 2 or 3 columns, from 40rem wide (3 from 64rem); one column below. |
| `dividers?` | `boolean` | `false` | A line between the items. |
| `layout?` | `"horizontal" \| "split" \| "stacked"` | `"horizontal"` | `horizontal` puts each label (fixed width) beside its value; `stacked` puts the value under its label; `split` puts the label at the left and the value at the right of one row. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Stacked

`layout="stacked"` puts each value under its label, for narrow places.

```tsx
import { DescriptionItem, DescriptionList } from "@coditas-ai/sunset-ui"

export default function DescriptionListStacked() {
  return (
    <DescriptionList layout="stacked">
      <DescriptionItem label="Client">Northwind Traders</DescriptionItem>
      <DescriptionItem label="Owner">Priya Shah</DescriptionItem>
      <DescriptionItem label="Start date">3 March 2026</DescriptionItem>
    </DescriptionList>
  )
}
```

## Summary

`summary` on the last item makes it the closing row, such as a total: a line above it and bold text.

```tsx
import { DescriptionItem, DescriptionList } from "@coditas-ai/sunset-ui"

export default function DescriptionListSummary() {
  return (
    <DescriptionList>
      <DescriptionItem label="Design">$4,200</DescriptionItem>
      <DescriptionItem label="Development">$11,800</DescriptionItem>
      <DescriptionItem label="Tax">$1,600</DescriptionItem>
      <DescriptionItem label="Total" summary>$17,600</DescriptionItem>
    </DescriptionList>
  )
}
```

## Split rows, columns and dividers

`layout="split"` puts the label at the left and the value at the right of one row. `columns` sets 2 or 3 columns from 40rem wide (3 from 64rem). `dividers` draws a line between items. `muted` on DescriptionItem sets an empty or secondary value in the muted colour.

```tsx
import { DescriptionItem, DescriptionList } from "@coditas-ai/sunset-ui"

export default function DescriptionListSplit() {
  return (
    <DescriptionList layout="split" columns={2} dividers>
      <DescriptionItem label="Plan">Team</DescriptionItem>
      <DescriptionItem label="Seats">12 of 15</DescriptionItem>
      <DescriptionItem label="Billing">Yearly</DescriptionItem>
      <DescriptionItem label="Tax ID" muted>Not set</DescriptionItem>
    </DescriptionList>
  )
}
```
