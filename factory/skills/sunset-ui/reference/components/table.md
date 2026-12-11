---
name: components/table.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/table.md.

# Table

Rows and columns of data.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Table, TableBody, TableCaption, TableCell, TableExpandButton, TableFooter, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- TableExpandButton must be inside a TableRow that has `detail`.

## Accessibility

- **Roles:** `table` with `columnheader`s; a clickable row is focusable.
- **Keyboard:** A clickable row: Tab reaches it, Enter activates it.

## Default

Header, body, footer and caption.

```tsx
import { Table, TableBody, TableCaption, TableCell, TableFooter, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

const invoices = [
  { id: "INV001", status: "Paid", amount: "$250.00" },
  { id: "INV002", status: "Pending", amount: "$150.00" },
  { id: "INV003", status: "Unpaid", amount: "$350.00" },
]

export default function TableDefault() {
  return (
    <Table>
      <TableCaption>Recent invoices.</TableCaption>
      <TableHeader>
        <TableRow>
          <TableHead>Invoice</TableHead>
          <TableHead>Status</TableHead>
          <TableHead>Amount</TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        {invoices.map((i) => (
          <TableRow key={i.id}>
            <TableCell>{i.id}</TableCell>
            <TableCell>{i.status}</TableCell>
            <TableCell>{i.amount}</TableCell>
          </TableRow>
        ))}
      </TableBody>
      <TableFooter>
        <TableRow>
          <TableCell colSpan={2}>Total</TableCell>
          <TableCell>$750.00</TableCell>
        </TableRow>
      </TableFooter>
    </Table>
  )
}
```

#### Table

| Prop | Type | Default | Description |
|---|---|---|---|
| `bleed?` | `boolean` | `false` | Inside a Card, CardContent: runs the table edge to edge, past the card's side padding (the first and last column keep that padding for their text). |
| `density?` | `"comfortable" \| "compact" \| "default"` | `"default"` | Row height and cell padding: `compact` (32px rows), `default` (40px) or `comfortable` (48px, wider gaps between columns). |
| `maxHeight?` | `Length` | — | The table scrolls inside a box this tall (number = px, or any CSS length), in both directions. Default: none (as tall as its rows). |
| `mutedHeader?` | `boolean` | — | The header row in small uppercase muted text on a light tint, with the line under it. Default: `false` (normal-case header text on the table's background). |
| `stickyFirstColumn?` | `boolean` | `false` | The first column stays in view while a wide table scrolls sideways (an invoice number, a name). |
| `stickyHeader?` | `boolean` | `false` | The header row stays in view while the rows scroll. With `maxHeight` it pins to the top of the table's own scroll box; without it, to the top of the page (or of the nearest box that scrolls), and the table then doesn't scroll sideways, so give a wide table a `maxHeight`. |
| `stickyLastColumn?` | `boolean` | `false` | The last column stays at the right edge, with a soft shadow, while a wide table scrolls sideways (a row's actions). |
| `striped?` | `boolean` | `false` | Shades every other body row, so a long row is easy to follow. |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TableBody

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TableCaption

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TableCell

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"center" \| "left" \| "numeric" \| "right"` | `inherits (left)` | Text alignment: `left`, `center`, `right`, or `numeric` (right, with figures of equal width). |
| `maxWidth?` | `Length` | `none` | The cell's maximum width (number = px, or any CSS length). With `truncate`, longer text ends in "…". |
| `minWidth?` | `Length` | `none` | The column's minimum width (number = px, or any CSS length), e.g. so names don't wrap into a narrow column. |
| `tone?` | `"destructive" \| "info" \| "success" \| "warning"` | `none` | Tints the cell for a state: `success`, `warning`, `info` or `destructive`. |
| `truncate?` | `boolean` | `false` | Cuts text that doesn't fit to one line ending in "…". Needs a `width` or `maxWidth`. |
| `verticalAlign?` | `"middle" \| "top"` | — | Vertical alignment: `top` (for a cell whose neighbours run to several lines) or `middle`. Default: the row's, else `"middle"`. |
| `width?` | `Length` | — | The column's width (number = px, or any CSS length). Set it on the header cell; the rest of the column follows. Default: sized to content. |
| `wrap?` | `boolean` | `false` | Lets long text wrap onto several lines (notes, descriptions) instead of keeping to one. |
| … | | | Plus 285 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TableExpandButton

The caret that opens and closes an expandable row's detail (TableRow `detail`). Put it in one of that row's cells. It turns to point down while the detail is open.

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TableFooter

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TableHead

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"center" \| "left" \| "numeric" \| "right"` | `"left"` | Text alignment: `left`, `center`, `right`, or `numeric` (right, with figures of equal width). |
| `maxWidth?` | `Length` | `none` | The cell's maximum width (number = px, or any CSS length). With `truncate`, longer text ends in "…". |
| `minWidth?` | `Length` | `none` | The column's minimum width (number = px, or any CSS length), e.g. so names don't wrap into a narrow column. |
| `truncate?` | `boolean` | `false` | Cuts text that doesn't fit to one line ending in "…". Needs a `width` or `maxWidth`. |
| `width?` | `Length` | — | The column's width (number = px, or any CSS length). Set it on the header cell; the rest of the column follows. Default: sized to content. |
| … | | | Plus 283 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TableHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TableRow

| Prop | Type | Default | Description |
|---|---|---|---|
| `clickable?` | `boolean` | `false` | The row acts as a button: pointer cursor, focusable, and Enter does what a click does (put the action in `onClick`). |
| `defaultExpanded?` | `boolean` | `false` | Whether the detail row starts open (uncontrolled). |
| `detail?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | Makes the row expandable: this content opens in a full-width row under it. Put a `TableExpandButton` in one of the row's cells (usually the first) to open and close it. |
| `expanded?` | `boolean` | `uncontrolled` | Whether the detail row is open, if you control it. |
| `highlight?` | `"destructive" \| "info" \| "success" \| "warning"` | `none` | Tints the row in a state's light colour, kept on hover: a new row, one needing attention, one that failed. Say why in the row's text too. |
| `onExpandedChange?` | `(expanded: boolean) => void` | — | Called with the new state when the detail row opens or closes. |
| `selected?` | `boolean` | `false` | Marks the row as selected: a filled background and `aria-selected`. |
| `verticalAlign?` | `"middle" \| "top"` | `"middle"` | Vertical alignment of every cell in the row: `top` for rows with multi-line content, or `middle`. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Tone

`tone` on a TableCell tints that cell: success, warning, info or destructive.

```tsx
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

const rows = [
  { id: "INV001", status: "Paid", tone: "success" },
  { id: "INV002", status: "Pending", tone: "warning" },
  { id: "INV003", status: "Draft", tone: "info" },
  { id: "INV004", status: "Overdue", tone: "destructive" },
] as const

export default function TableTone() {
  return (
    <Table>
      <TableHeader>
        <TableRow>
          <TableHead>Invoice</TableHead>
          <TableHead>Status</TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        {rows.map((r) => (
          <TableRow key={r.id}>
            <TableCell>{r.id}</TableCell>
            <TableCell tone={r.tone}>{r.status}</TableCell>
          </TableRow>
        ))}
      </TableBody>
    </Table>
  )
}
```

## Alignment

`align` on TableHead and TableCell: `left`, `center`, `right`, or `numeric` (right, with figures of equal width). Header rows don't tint on hover.

```tsx
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

export default function TableAlign() {
  return (
    <Table>
      <TableHeader>
        <TableRow>
          <TableHead>Item</TableHead>
          <TableHead align="center">Qty</TableHead>
          <TableHead align="numeric">Amount</TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        <TableRow>
          <TableCell>Licence</TableCell>
          <TableCell align="center">2</TableCell>
          <TableCell align="numeric">1,200.00</TableCell>
        </TableRow>
        <TableRow>
          <TableCell>Support</TableCell>
          <TableCell align="center">11</TableCell>
          <TableCell align="numeric">88.50</TableCell>
        </TableRow>
      </TableBody>
    </Table>
  )
}
```

## Clickable rows

`clickable` on TableRow gives a pointer cursor, makes the row focusable and lets Enter do what a click does. Put the action in `onClick`.

```tsx
"use client"

import { useState } from "react"
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow, Stack } from "@coditas-ai/sunset-ui"

export default function TableClickable() {
  const [opened, setOpened] = useState("nothing yet")
  return (
    <Stack gap={2}>
      <Table>
        <TableHeader>
          <TableRow>
            <TableHead>Name</TableHead>
            <TableHead>Role</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          <TableRow clickable onClick={() => setOpened("Ada")}>
            <TableCell>Ada</TableCell>
            <TableCell>Engineer</TableCell>
          </TableRow>
          <TableRow clickable onClick={() => setOpened("Grace")}>
            <TableCell>Grace</TableCell>
            <TableCell>Admiral</TableCell>
          </TableRow>
        </TableBody>
      </Table>
      <div style={{ fontSize: "0.875rem" }}>Opened: {opened}. Click a row, or Tab to it and press Enter.</div>
    </Stack>
  )
}
```

## Bleed

`bleed` inside a CardContent runs the table edge to edge, past the card's side padding. The first and last column keep that padding for their text.

```tsx
import { Card, CardContent, CardHeader, CardTitle, Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

export default function TableBleed() {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Team</CardTitle>
      </CardHeader>
      <CardContent>
        <Table bleed>
          <TableHeader>
            <TableRow>
              <TableHead>Name</TableHead>
              <TableHead>Role</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            <TableRow>
              <TableCell>Ada</TableCell>
              <TableCell>Engineer</TableCell>
            </TableRow>
            <TableRow>
              <TableCell>Grace</TableCell>
              <TableCell>Admiral</TableCell>
            </TableRow>
          </TableBody>
        </Table>
      </CardContent>
    </Card>
  )
}
```

## Sticky header and columns

`stickyHeader` keeps the header row in view, `stickyFirstColumn` the first column and `stickyLastColumn` the last (with a soft shadow), while the rows scroll. `maxHeight` makes the table scroll inside a box that tall, both ways; without it a sticky header pins to the page and the table doesn't scroll sideways.

```tsx
import { Button, Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

const invoices = [
  "INV-1001", "INV-1002", "INV-1003", "INV-1004", "INV-1005", "INV-1006", "INV-1007", "INV-1008",
  "INV-1009", "INV-1010", "INV-1011", "INV-1012",
]

export default function TableSticky() {
  return (
    <Table stickyHeader stickyFirstColumn stickyLastColumn maxHeight={240}>
      <TableHeader>
        <TableRow>
          <TableHead>Invoice</TableHead>
          <TableHead>Client</TableHead>
          <TableHead>Project</TableHead>
          <TableHead>Issued</TableHead>
          <TableHead>Due</TableHead>
          <TableHead>Owner</TableHead>
          <TableHead align="numeric">Amount</TableHead>
          <TableHead align="right">Actions</TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        {invoices.map((invoice) => (
          <TableRow key={invoice}>
            <TableCell>{invoice}</TableCell>
            <TableCell>Northwind Traders</TableCell>
            <TableCell>Data platform rebuild</TableCell>
            <TableCell>1 Nov 2026</TableCell>
            <TableCell>1 Dec 2026</TableCell>
            <TableCell>Priya Sharma</TableCell>
            <TableCell align="numeric">12,400.00</TableCell>
            <TableCell align="right">
              <Button variant="ghost" size="small">View</Button>
            </TableCell>
          </TableRow>
        ))}
      </TableBody>
    </Table>
  )
}
```

## Column width, truncation and wrapping

`width`, `minWidth` and `maxWidth` on TableHead and TableCell (a number is px). `truncate` cuts text to one line ending in … (it needs a width). `wrap` lets a cell's text run onto several lines; `verticalAlign="top"` on a TableRow or TableCell lines the other cells up with its first line.

```tsx
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

export default function TableColumns() {
  return (
    <Table>
      <TableHeader>
        <TableRow>
          <TableHead minWidth={160}>Employee</TableHead>
          <TableHead width={190}>Email</TableHead>
          <TableHead>Notes</TableHead>
          <TableHead width={96} align="numeric">Hours</TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        <TableRow verticalAlign="top">
          <TableCell>Ananya Deshpande</TableCell>
          <TableCell maxWidth={190} truncate>ananya.deshpande@northwind.example</TableCell>
          <TableCell wrap>Moved to the data platform team mid-month; the hours before the move are billed to the old project.</TableCell>
          <TableCell align="numeric">164</TableCell>
        </TableRow>
        <TableRow verticalAlign="top">
          <TableCell>Rahul Iyer</TableCell>
          <TableCell maxWidth={190} truncate>rahul.iyer@northwind.example</TableCell>
          <TableCell wrap>On leave for a week.</TableCell>
          <TableCell align="numeric">120</TableCell>
        </TableRow>
      </TableBody>
    </Table>
  )
}
```

## Density and stripes

`density`: `compact` (32px rows), `default` (40px) or `comfortable` (48px, more room between columns). `striped` shades every other row.

```tsx
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow, Stack } from "@coditas-ai/sunset-ui"

export default function TableDensity() {
  return (
    <Stack gap={6}>
      <Table density="compact" striped>
        <TableHeader>
          <TableRow>
            <TableHead>Compact, striped</TableHead>
            <TableHead align="numeric">Actuals</TableHead>
            <TableHead align="numeric">Forecast</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          <TableRow><TableCell>October</TableCell><TableCell align="numeric">4.2</TableCell><TableCell align="numeric">4.0</TableCell></TableRow>
          <TableRow><TableCell>November</TableCell><TableCell align="numeric">4.6</TableCell><TableCell align="numeric">4.4</TableCell></TableRow>
          <TableRow><TableCell>December</TableCell><TableCell align="numeric">3.9</TableCell><TableCell align="numeric">4.1</TableCell></TableRow>
          <TableRow><TableCell>January</TableCell><TableCell align="numeric">4.8</TableCell><TableCell align="numeric">4.5</TableCell></TableRow>
        </TableBody>
      </Table>
      <Table density="comfortable">
        <TableHeader>
          <TableRow>
            <TableHead>Comfortable</TableHead>
            <TableHead align="numeric">Actuals</TableHead>
            <TableHead align="numeric">Forecast</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          <TableRow><TableCell>October</TableCell><TableCell align="numeric">4.2</TableCell><TableCell align="numeric">4.0</TableCell></TableRow>
          <TableRow><TableCell>November</TableCell><TableCell align="numeric">4.6</TableCell><TableCell align="numeric">4.4</TableCell></TableRow>
        </TableBody>
      </Table>
    </Stack>
  )
}
```

## Muted header

`mutedHeader` sets the header row in small uppercase muted text on a light tint, with the line under it, for dense report tables. Rows keep their dividers.

```tsx
import { Badge, Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

export default function TableMutedHeader() {
  return (
    <Table mutedHeader>
      <TableHeader>
        <TableRow>
          <TableHead>Project</TableHead>
          <TableHead>Owner</TableHead>
          <TableHead>Health</TableHead>
          <TableHead align="numeric">Budget used</TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        <TableRow><TableCell>Atlas</TableCell><TableCell>Asha Rao</TableCell><TableCell><Badge variant="success">On track</Badge></TableCell><TableCell align="numeric">62%</TableCell></TableRow>
        <TableRow><TableCell>Beacon</TableCell><TableCell>Dev Patel</TableCell><TableCell><Badge variant="warning">At risk</Badge></TableCell><TableCell align="numeric">88%</TableCell></TableRow>
        <TableRow><TableCell>Compass</TableCell><TableCell>Meera Shah</TableCell><TableCell><Badge variant="success">On track</Badge></TableCell><TableCell align="numeric">41%</TableCell></TableRow>
      </TableBody>
    </Table>
  )
}
```

## Expandable rows

`detail` on a TableRow makes it open a full-width row of detail under it; a `TableExpandButton` in one of its cells opens and closes it. `defaultExpanded` starts it open; `expanded` and `onExpandedChange` control it.

```tsx
import { Table, TableBody, TableCell, TableExpandButton, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

export default function TableExpand() {
  return (
    <Table>
      <TableHeader>
        <TableRow>
          <TableHead width={40} aria-label="Details" />
          <TableHead>Field</TableHead>
          <TableHead>Value</TableHead>
          <TableHead>Layer</TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        <TableRow defaultExpanded detail="Set to 0.2 by the agent default, then 0.4 by the workflow, then 0.7 by this run.">
          <TableCell><TableExpandButton /></TableCell>
          <TableCell>temperature</TableCell>
          <TableCell>0.7</TableCell>
          <TableCell>Run</TableCell>
        </TableRow>
        <TableRow detail="Set to 2,048 by the agent default; nothing overrides it.">
          <TableCell><TableExpandButton /></TableCell>
          <TableCell>max_tokens</TableCell>
          <TableCell>2,048</TableCell>
          <TableCell>Agent</TableCell>
        </TableRow>
      </TableBody>
    </Table>
  )
}
```

## Highlighted rows

`highlight` on TableRow tints the row in a state's light colour, kept on hover: `info`, `success`, `warning` or `destructive`. Say why in the row's text too.

```tsx
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

export default function TableHighlight() {
  return (
    <Table>
      <TableHeader>
        <TableRow><TableHead>Invoice</TableHead><TableHead>Status</TableHead><TableHead align="numeric">Amount</TableHead></TableRow>
      </TableHeader>
      <TableBody>
        <TableRow><TableCell>INV-1041</TableCell><TableCell>Paid</TableCell><TableCell align="numeric">$1,200</TableCell></TableRow>
        <TableRow highlight="warning"><TableCell>INV-1042</TableCell><TableCell>Overdue 3 days</TableCell><TableCell align="numeric">$860</TableCell></TableRow>
        <TableRow highlight="success"><TableCell>INV-1043</TableCell><TableCell>New</TableCell><TableCell align="numeric">$2,400</TableCell></TableRow>
      </TableBody>
    </Table>
  )
}
```
