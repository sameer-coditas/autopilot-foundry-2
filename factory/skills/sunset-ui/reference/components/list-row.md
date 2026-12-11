---
name: components/list-row.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/list-row.md.

# ListRow

One row of a widget's list: a leading slot, a title and a meta line, and a trailing slot.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ListRow } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A row, a button or link when clickable.
- **Keyboard:** Tab and Enter when clickable.

## Default

`leading` is a checkbox, an icon, an avatar or a time; `trailing` is a badge or an icon button. A row with `onClick` fills on hover and can be focused; `selected` keeps the fill. Put rows in an `ItemGroup`.

```tsx
"use client"

import { FileTextIcon } from "@phosphor-icons/react/ssr"
import { Badge, ItemGroup, ListRow } from "@coditas-ai/sunset-ui"

export default function ListRowDefault() {
  return (
    <ItemGroup gap="none">
      <ListRow leading={<FileTextIcon />} title="Q4 proposal.pdf" meta="Edited today" trailing={<Badge variant="success">Sent</Badge>} />
      <ListRow leading={<FileTextIcon />} title="Onboarding checklist.docx" meta="Edited yesterday" selected onClick={() => {}} />
      <ListRow leading={<FileTextIcon />} title="Pricing notes.md" meta="Edited 3 days ago" onClick={() => {}} />
    </ItemGroup>
  )
}
```

#### ListRow

One row of a list: a leading slot, a title with a line of meta under it, and a trailing slot. Todo, the calendar agenda and other widgets share it.

| Prop | Type | Default | Description |
|---|---|---|---|
| `hoverFill?` | `boolean` | `true` | A row with `onClick` fills with the accent colour on hover. `false` switches that off. |
| `href?` | `string` | `none` | Makes the row a link (an `<a>`), with the accent fill on hover (VENDR-G066). |
| `leading?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | Before the title: a checkbox, an icon, an avatar or a time. |
| `leadingChip?` | `boolean` | `false` | Puts `leading` (an icon) in a round muted chip, as in an activity feed. |
| `meta?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A smaller line under the title. |
| `selected?` | `boolean` | `false` | Marks the row as the chosen one: it keeps the accent fill. |
| `target?` | `string` | — | Where to open the link, such as `"_blank"`. Only with `href`. |
| `title` | `ReactNode` | — | The row's main text. |
| `trailing?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | After the title, at the end of the row: a badge or an icon button. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Icon chip

`leadingChip` puts the leading icon in a round 32px muted chip, as in an activity feed.

```tsx
import { BriefcaseIcon, CoffeeIcon } from "@phosphor-icons/react/ssr"
import { ItemGroup, ListRow } from "@coditas-ai/sunset-ui"

export default function ListRowChip() {
  return (
    <ItemGroup>
      <ListRow leadingChip leading={<BriefcaseIcon />} title="Acme Corp payroll" meta="Salary · Checking · 09:00" trailing="+$3,100.00" />
      <ListRow leadingChip leading={<CoffeeIcon />} title="Bean & Bloom" meta="Dining out · Credit card · 08:12" trailing="−$6.80" />
    </ItemGroup>
  )
}
```

## As a link

`href` makes the whole row a link, with the accent fill on hover; `target` opens it elsewhere.

```tsx
import { FileTextIcon } from "@phosphor-icons/react/ssr"
import { Badge, ItemGroup, ListRow } from "@coditas-ai/sunset-ui"

export default function ListRowLink() {
  return (
    <ItemGroup gap="none">
      <ListRow href="#invoice-1042" leading={<FileTextIcon />} leadingChip title="Invoice 1042" meta="Acme Corp · due 12 Dec" trailing={<Badge variant="warning">Due soon</Badge>} />
      <ListRow href="#invoice-1041" leading={<FileTextIcon />} leadingChip title="Invoice 1041" meta="Globex · paid 2 Dec" trailing={<Badge variant="success">Paid</Badge>} />
    </ItemGroup>
  )
}
```
