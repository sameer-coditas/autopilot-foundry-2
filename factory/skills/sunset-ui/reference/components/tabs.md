---
name: components/tabs.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/tabs.md.

# Tabs

Switches between panels of content in the same place.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Tabs, TabsContent, TabsLabel, TabsList, TabsTrigger } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `tablist` of `tab` (`aria-selected`), each controlling a `tabpanel`.
- **Keyboard:** Tab enters the list at the selected tab; arrows move and select; Home/End jump; Tab moves on to the panel.
- **Notes:** A list with no panels (navigation tabs) drops `aria-controls`. The focus ring shows for the keyboard only.

## Default

Two list styles: filled and underlined.

```tsx
import { Tabs, TabsContent, TabsList, TabsTrigger, Stack } from "@coditas-ai/sunset-ui"

export default function TabsDefault() {
  return (
    <Stack gap={6}>
      <Tabs defaultValue="account">
        <TabsList>
          <TabsTrigger value="account">Account</TabsTrigger>
          <TabsTrigger value="password">Password</TabsTrigger>
        </TabsList>
        <TabsContent value="account">Account settings.</TabsContent>
        <TabsContent value="password">Change your password.</TabsContent>
      </Tabs>
      <Tabs defaultValue="overview">
        <TabsList variant="line">
          <TabsTrigger value="overview">Overview</TabsTrigger>
          <TabsTrigger value="activity">Activity</TabsTrigger>
        </TabsList>
        <TabsContent value="overview">The underlined style.</TabsContent>
        <TabsContent value="activity">Recent activity.</TabsContent>
      </Tabs>
    </Stack>
  )
}
```

#### Tabs

| Prop | Type | Default | Description |
|---|---|---|---|
| `bare?` | `boolean` | `false` | No box of its own (`display: contents`), so the TabsList and the TabsContents can sit apart anywhere inside it: the list in a TopBar or PageHeader, the panels in the page. |
| `fill?` | `boolean` | `false` | Fills the rest of its flex parent's height; the selected panel scrolls inside it. |
| `activationMode?` | `"automatic" \| "manual"` | — | Whether a tab is activated automatically or manually. |
| `defaultValue?` | `string` | — | The value of the tab to select by default, if uncontrolled |
| `dir?` | `Direction` | — | The direction of navigation between toolbar items. |
| `onValueChange?` | `(value: string) => void` | — | A function called when a new tab is selected |
| `orientation?` | `"horizontal" \| "vertical"` | — | The orientation the tabs are layed out. Mainly so arrow navigation is done accordingly (left & right vs. up & down) |
| `value?` | `string` | — | The value for the selected tab, if controlled |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TabsContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `keepMounted?` | `boolean` | `false` | Keeps the panel rendered (hidden) while another tab is selected, so its state (a scroll position, a form's values, a chart) survives switching away and back. |
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `value` | `string` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TabsList

| Prop | Type | Default | Description |
|---|---|---|---|
| `dividers?` | `boolean` | `false` | A thin line between neighbouring tabs (hidden next to the selected one in the pill). |
| `end?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | Content at the end of the tab row, outside the tab list: a button, a search field, a count. |
| `size?` | `"comfortable" \| "default"` | `"default"` | `variant="default"` only: `default` is a 32px pill; `comfortable` is a 42px pill with 4px padding and 6×14px tabs, for a prominent switch. |
| `sticky?` | `boolean` | `false` | Sticks to the top of the scrolling container while its panel scrolls, on the page background. |
| `tone?` | `"accent" \| "default"` | `"default"` | `variant="default"` only: `accent` draws the pill in the light brand blue (the look before 0.17). |
| `variant?` | `"default" \| "line" \| "nav"` | `"default"` | `default`: tabs sit in a pill of the page grey and the selected one is white. `line`: no background; the selected tab is underlined. `nav`: a section menu for a vertical Tabs: full-width rows, a muted fill on hover, and the selected row filled with a primary bar at its start. Group rows under a `TabsLabel`. |
| `loop?` | `boolean` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TabsTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `count?` | `string \| number` | `none` | A small count after the label, e.g. `12`. |
| `locked?` | `string \| boolean` | `false` | Marks the tab as locked: a lock icon after the label. It can still be selected. A string is the reason, shown as the tab's tooltip. |
| `square?` | `boolean` | `false` | An icon-only tab: equal padding on every side. Give it an `aria-label` (and a `title` for a tooltip). |
| `value` | `string` | — | — |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## As a filter

A TabsList with no TabsContent: control `value` and use it to filter or switch your own content. Keyboard and selection work the same.

```tsx
"use client"

import * as React from "react"
import { Badge, Tabs, TabsList, TabsTrigger, Stack } from "@coditas-ai/sunset-ui"

const PEOPLE = [
  { name: "Ada Lovelace", status: "active" },
  { name: "Grace Hopper", status: "invited" },
  { name: "Alan Turing", status: "active" },
]

// Tabs as a filter: a TabsList with no TabsContent. The selected value drives your own content.
export default function TabsListOnly() {
  const [status, setStatus] = React.useState("all")
  const shown = PEOPLE.filter((p) => status === "all" || p.status === status)
  return (
    <Stack gap={3}>
      <Tabs value={status} onValueChange={setStatus}>
        <TabsList>
          <TabsTrigger value="all">All</TabsTrigger>
          <TabsTrigger value="active">Active</TabsTrigger>
          <TabsTrigger value="invited">Invited</TabsTrigger>
        </TabsList>
      </Tabs>
      <ul style={{ margin: 0, padding: 0, listStyle: "none", display: "grid", gap: "var(--sunset-space-2)" }}>
        {shown.map((p) => (
          <li key={p.name} style={{ display: "flex", justifyContent: "space-between" }}>
            {p.name} <Badge variant={p.status === "active" ? "success" : "secondary"}>{p.status}</Badge>
          </li>
        ))}
      </ul>
    </Stack>
  )
}
```

## Sizes, tone and icon tabs

The default pill is the page grey with the selected tab in white. `size="comfortable"` makes a 42px pill for a prominent switch, `tone="accent"` draws it in the light brand blue, and `square` on a TabsTrigger makes an icon-only tab: give it an `aria-label`.

```tsx
import { Tabs, TabsList, TabsTrigger, Stack } from "@coditas-ai/sunset-ui"
import { ListBulletsIcon, SquaresFourIcon } from "@phosphor-icons/react/ssr"

export default function TabsSizes() {
  return (
    <Stack gap={4}>
      <Tabs defaultValue="table">
        <TabsList size="comfortable">
          <TabsTrigger value="table">Table</TabsTrigger>
          <TabsTrigger value="cards">Cards</TabsTrigger>
        </TabsList>
      </Tabs>
      <Tabs defaultValue="week">
        <TabsList tone="accent">
          <TabsTrigger value="day">Day</TabsTrigger>
          <TabsTrigger value="week">Week</TabsTrigger>
          <TabsTrigger value="month">Month</TabsTrigger>
        </TabsList>
      </Tabs>
      <Tabs defaultValue="list">
        <TabsList>
          <TabsTrigger value="list" square aria-label="List view" title="List view">
            <ListBulletsIcon />
          </TabsTrigger>
          <TabsTrigger value="grid" square aria-label="Grid view" title="Grid view">
            <SquaresFourIcon />
          </TabsTrigger>
        </TabsList>
      </Tabs>
    </Stack>
  )
}
```

## End content, dividers and fill

`end` puts a button or field at the end of the tab row (outside the tablist), `dividers` draws a line between tabs, and `sticky` keeps the row at the top while the panel scrolls. `fill` on Tabs fills the rest of the height and scrolls the panel; `keepMounted` on a TabsContent keeps its state while another tab is selected. `bare` on Tabs gives it no box, so the list and the panels can sit apart (the list in a TopBar, the panels in the page).

```tsx
import { Button, Stack, Tabs, TabsContent, TabsList, TabsTrigger, Text } from "@coditas-ai/sunset-ui"
import { PlusIcon } from "@phosphor-icons/react/ssr"

export default function TabsBar() {
  return (
    <Tabs defaultValue="open" fill>
        <TabsList
          variant="line"
          dividers
          sticky
          end={
            <Button size="small" variant="secondary">
              <PlusIcon data-icon="inline-start" />
              New request
            </Button>
          }
        >
          <TabsTrigger value="open" count={4}>Open</TabsTrigger>
          <TabsTrigger value="review">In review</TabsTrigger>
          <TabsTrigger value="closed">Closed</TabsTrigger>
        </TabsList>
        <TabsContent value="open" keepMounted>
          <Stack gap={2}>
            {Array.from({ length: 12 }, (_, i) => (
              <Text as="p" key={i}>Request {i + 1}: the panel scrolls in the rest of the height; the tab row stays put.</Text>
            ))}
          </Stack>
        </TabsContent>
        <TabsContent value="review">Nothing in review.</TabsContent>
        <TabsContent value="closed">Nothing closed this week.</TabsContent>
      </Tabs>
  )
}
```

## Count, locked and overflow

`count` adds a number after the label. `locked` adds a lock icon (a string is the reason, shown as the tab's tooltip); a locked tab can still be selected. The list scrolls sideways when its tabs don't fit.

```tsx
import { Tabs, TabsContent, TabsList, TabsTrigger, Stack } from "@coditas-ai/sunset-ui"

export default function TabsExtras() {
  return (
    <Stack gap={4}>
      <Tabs defaultValue="all">
        <TabsList>
          <TabsTrigger value="all" count={12}>All</TabsTrigger>
          <TabsTrigger value="open" count={3}>Open</TabsTrigger>
          <TabsTrigger value="reports" locked="Upgrade to see reports">Reports</TabsTrigger>
        </TabsList>
        <TabsContent value="all">A count after the label; a locked tab shows a lock and can still be selected.</TabsContent>
        <TabsContent value="open">Open items.</TabsContent>
        <TabsContent value="reports">Locked, but selectable: show what unlocking gives.</TabsContent>
      </Tabs>
      <Tabs defaultValue="t1">
        <TabsList variant="line">
          {Array.from({ length: 9 }, (_, i) => (
            <TabsTrigger key={i} value={`t${i + 1}`}>Section {i + 1}</TabsTrigger>
          ))}
        </TabsList>
        <TabsContent value="t1">The list scrolls sideways when the tabs don&apos;t fit.</TabsContent>
      </Tabs>
    </Stack>
  )
}
```

## Section menu

`variant="nav"` on the TabsList of a vertical Tabs makes a section menu: full-width rows, a muted fill on hover, and the selected row filled with a primary bar at its start. `TabsLabel` adds a small uppercase heading above a group of rows. Use it to move between sections of a long page, with `value` following the scroll.

```tsx
import { Tabs, TabsLabel, TabsList, TabsTrigger } from "@coditas-ai/sunset-ui"

export default function TabsNav() {
  return (
    <Tabs defaultValue="basic" orientation="vertical">
      <TabsList variant="nav" aria-label="Settings sections">
        <TabsTrigger value="basic">Basic settings</TabsTrigger>
        <TabsLabel>Authentication</TabsLabel>
        <TabsTrigger value="email">Email</TabsTrigger>
        <TabsTrigger value="two-factor">Two-factor auth</TabsTrigger>
        <TabsLabel>Advanced settings</TabsLabel>
        <TabsTrigger value="preferences">Preferences</TabsTrigger>
        <TabsTrigger value="notifications">Notifications</TabsTrigger>
      </TabsList>
    </Tabs>
  )
}
```

#### TabsLabel

A small uppercase heading inside a `nav` TabsList, above the tabs it groups ("Authentication", "Advanced settings").

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
