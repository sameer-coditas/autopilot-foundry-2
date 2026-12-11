---
name: components/data-table.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/data-table.md.

# Data table

Small parts that sit on Table: toolbar, filters, sortable headers, selection, row actions and a pager. You keep the data and the state.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { DataTableFilterBar, DataTablePager, DataTableSelectionBar, DataTableToolbar, RowActions, SelectAllCheckbox, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `RowActions` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `table`; sortable headers are buttons with `aria-sort`; row checkboxes are named.
- **Keyboard:** Tab moves through the header buttons, checkboxes and pager; Enter or Space sorts or selects.

## Default

A table with every part. Sorting, filtering, paging and selection are state in your page; the parts only show it and report changes. `selected` on a TableRow fills the row.

```tsx
"use client"

import * as React from "react"
import {
  Button,
  Checkbox,
  DataTableFilterBar,
  DataTablePager,
  DataTableSelectionBar,
  DataTableToolbar,
  DropdownMenuItem,
  Input,
  NativeSelect,
  NativeSelectOption,
  RowActions,
  SelectAllCheckbox,
  SortableTableHead,
  Table,
  TableBody,
  TableCell,
  TableHeader,
  TableHead,
  TableRow,
} from "@coditas-ai/sunset-ui"

type Sort = "none" | "asc" | "desc"

const names = ["Ada", "Grace", "Linus", "Margaret", "Dennis", "Barbara", "Alan", "Radia", "Ken", "Frances", "Tim", "Hedy"]
const roles = ["Engineer", "Designer", "Manager"]
const rows = Array.from({ length: 36 }, (_, i) => ({
  id: i + 1,
  name: `${names[i % names.length]} ${i < names.length ? "Lovelace" : "Hopper"}`,
  role: roles[i % roles.length],
  seats: ((i * 37) % 90) + 10,
}))

export default function DataTableDefault() {
  const [search, setSearch] = React.useState("")
  const [role, setRole] = React.useState("")
  const [sortKey, setSortKey] = React.useState<"name" | "seats">("name")
  const [sort, setSort] = React.useState<Sort>("none")
  const [page, setPage] = React.useState(1)
  const [pageSize, setPageSize] = React.useState(10)
  const [selected, setSelected] = React.useState<number[]>([])

  const filtered = rows.filter((r) => r.name.toLowerCase().includes(search.toLowerCase()) && (!role || r.role === role))
  const sorted =
    sort === "none"
      ? filtered
      : [...filtered].sort((a, b) => (sortKey === "name" ? a.name.localeCompare(b.name) : a.seats - b.seats) * (sort === "asc" ? 1 : -1))
  const visible = sorted.slice((page - 1) * pageSize, page * pageSize)
  const visibleIds = visible.map((r) => r.id)
  const selectedVisible = visibleIds.filter((id) => selected.includes(id)).length
  const activeFilters = (search ? 1 : 0) + (role ? 1 : 0)

  const sortBy = (key: "name" | "seats") => (next: Sort) => {
    setSortKey(key)
    setSort(next)
  }
  const filter = (apply: () => void) => {
    apply()
    setPage(1)
    setSelected([])
  }

  return (
    <>
      <DataTableToolbar actions={<Button>Invite</Button>}>
        <Input
          aria-label="Search people"
          placeholder="Search people"
          value={search}
          onChange={(e) => filter(() => setSearch(e.target.value))}
        />
      </DataTableToolbar>
      <DataTableFilterBar
        activeCount={activeFilters}
        onClear={() => filter(() => { setSearch(""); setRole("") })}
      >
        <NativeSelect aria-label="Role" value={role} onChange={(e) => filter(() => setRole(e.target.value))}>
          <NativeSelectOption value="">All roles</NativeSelectOption>
          {roles.map((r) => <NativeSelectOption key={r} value={r}>{r}</NativeSelectOption>)}
        </NativeSelect>
      </DataTableFilterBar>
      <DataTableSelectionBar count={selected.length}>
        <Button size="small" variant="secondary" onClick={() => setSelected([])}>Clear selection</Button>
      </DataTableSelectionBar>
      <Table>
        <TableHeader>
          <TableRow>
            <TableHead>
              <SelectAllCheckbox
                selectedCount={selectedVisible}
                total={visible.length}
                onSelectAllChange={(all) =>
                  setSelected((s) => (all ? [...new Set([...s, ...visibleIds])] : s.filter((id) => !visibleIds.includes(id))))
                }
              />
            </TableHead>
            <SortableTableHead sort={sortKey === "name" ? sort : "none"} onSortChange={sortBy("name")}>Name</SortableTableHead>
            <TableHead>Role</TableHead>
            <SortableTableHead align="numeric" sort={sortKey === "seats" ? sort : "none"} onSortChange={sortBy("seats")}>Seats</SortableTableHead>
            <TableHead align="right">Actions</TableHead>
          </TableRow>
        </TableHeader>
        <TableBody>
          {visible.map((r) => (
            <TableRow key={r.id} selected={selected.includes(r.id)}>
              <TableCell>
                <Checkbox
                  aria-label={`Select ${r.name}`}
                  checked={selected.includes(r.id)}
                  onCheckedChange={(on) => setSelected((s) => (on === true ? [...s, r.id] : s.filter((id) => id !== r.id)))}
                />
              </TableCell>
              <TableCell>{r.name}</TableCell>
              <TableCell>{r.role}</TableCell>
              <TableCell align="numeric">{r.seats}</TableCell>
              <TableCell align="right">
                <RowActions label={`Actions for ${r.name}`}>
                  <DropdownMenuItem>Edit</DropdownMenuItem>
                  <DropdownMenuItem>Remove</DropdownMenuItem>
                </RowActions>
              </TableCell>
            </TableRow>
          ))}
        </TableBody>
      </Table>
      <DataTablePager
        page={page}
        pageSize={pageSize}
        total={sorted.length}
        onPageChange={setPage}
        onPageSizeChange={(n) => { setPageSize(n); setPage(1) }}
      />
    </>
  )
}
```

#### DataTableFilterBar

| Prop | Type | Default | Description |
|---|---|---|---|
| `activeCount?` | `number` | `0` | How many filters are set. The clear action shows it ("Clear filters (2)") and appears only above zero. |
| `onClear?` | `() => void` | — | Called when "Clear filters" is pressed. Without it the action is not shown. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DataTablePager

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | `false` | Insets the pager from the table's edges, level with the cells' text. |
| `label?` | `string` | — | What the rows are, after the range: `label="vendors"` shows "1–25 of 140 vendors". Default: none ("1–25 of 140"). |
| `onPageChange` | `(page: number) => void` | — | Called with the new page (from 1) when previous or next is pressed. |
| `onPageSizeChange?` | `(pageSize: number) => void` | — | Called with the new size when a rows-per-page option is picked. Without it the rows-per-page select is not shown. Going back to page 1 is yours to do. |
| `page` | `number` | — | The current page, counting from 1. |
| `pageNumbers?` | `boolean` | `false` | Numbered page buttons between previous and next, with "…" for the pages in between, so a user can jump to a page. |
| `pageSize` | `number` | — | Rows per page. |
| `pageSizeOptions?` | `number[]` | `[10, 25, 50]` | The rows-per-page choices; any sizes, 5 included. |
| `total` | `number` | — | Rows in all, across pages. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DataTableSelectionBar

| Prop | Type | Default | Description |
|---|---|---|---|
| `count` | `number` | — | How many rows are selected. The bar shows only above zero. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DataTableToolbar

| Prop | Type | Default | Description |
|---|---|---|---|
| `actions?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | Controls on the right: buttons, a menu. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### RowActions

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | The menu's items: DropdownMenuItem, DropdownMenuSeparator. |
| `label?` | `string` | `"Row actions"` | The accessible name of the trigger button. |

#### SelectAllCheckbox

| Prop | Type | Default | Description |
|---|---|---|---|
| `onSelectAllChange` | `(selectAll: boolean) => void` | — | Called with `true` to select every row, `false` to clear the selection. |
| `selectedCount` | `number` | — | How many rows are selected now. Shows checked when it equals `total`, a dash when it is between. |
| `total` | `number` | — | How many rows can be selected. |
| `required?` | `boolean` | — | — |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SortableTableHead

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"center" \| "left" \| "numeric" \| "right"` | `"left"` | Text alignment: `left`, `center`, `right`, or `numeric` (right, with figures of equal width). |
| `maxWidth?` | `Length` | `none` | The cell's maximum width (number = px, or any CSS length). With `truncate`, longer text ends in "…". |
| `minWidth?` | `Length` | `none` | The column's minimum width (number = px, or any CSS length), e.g. so names don't wrap into a narrow column. |
| `onSortChange?` | `(sort: SortDirection) => void` | — | Called with the next direction when the header is pressed: none, then asc, then desc, then none again. |
| `sort?` | `SortDirection` | `"none"` | The column's current sort: `none`, `asc` or `desc`. You keep it in state; the header only shows it. |
| `truncate?` | `boolean` | `false` | Cuts text that doesn't fit to one line ending in "…". Needs a `width` or `maxWidth`. |
| `width?` | `Length` | — | The column's width (number = px, or any CSS length). Set it on the header cell; the rest of the column follows. Default: sized to content. |
| … | | | Plus 282 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Pager

`label` names the rows after the range (“11–15 of 140 vendors”). `pageNumbers` adds numbered pages, with … for the pages between. `inset` lines the pager up with the cells' text. `pageSizeOptions` takes any sizes, 5 included.

```tsx
"use client"

import * as React from "react"
import { DataTablePager } from "@coditas-ai/sunset-ui"

export default function DataTablePagerPreview() {
  const [page, setPage] = React.useState(3)
  const [pageSize, setPageSize] = React.useState(5)
  return (
    <DataTablePager
      page={page}
      pageSize={pageSize}
      total={140}
      label="vendors"
      pageNumbers
      inset
      pageSizeOptions={[5, 10, 25]}
      onPageChange={setPage}
      onPageSizeChange={(size) => {
        setPageSize(size)
        setPage(1)
      }}
    />
  )
}
```
