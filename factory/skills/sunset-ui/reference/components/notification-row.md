---
name: components/notification-row.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/notification-row.md.

# NotificationRow

One notification as a clickable row: a category badge, the time, an unread dot, a title, a description and name pills.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { NotificationRow } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A row, a button or link when clickable; unread is said in text, not only by the dot.
- **Keyboard:** Tab and Enter when clickable.

## Default

`category` is a Badge in `categoryVariant` while the row is `unread`, grey once read. `time` is text your app writes ("2h ago"). `unread` adds a dot and makes the title bold. `pills` is a wrapping line of names. The row is a button: `onClick` opens the notification. Rows sit edge to edge with a line between them, so put them straight into a bordered box or a page's list.

```tsx
"use client"

import * as React from "react"
import { NotificationRow } from "@coditas-ai/sunset-ui"

export default function NotificationRowDefault() {
  const [read, setRead] = React.useState<string[]>(["3"])
  const open = (id: string) => setRead((ids) => (ids.includes(id) ? ids : [...ids, id]))
  return (
    <>
      <NotificationRow
        unread={!read.includes("1")}
        onClick={() => open("1")}
        category="Nomination"
        categoryVariant="info"
        time="2h ago"
        title="Three people were nominated for React advanced"
        description="Review the nominations before the batch starts on 8 December."
        pills={["Asha Rao", "Ravi Kumar", "Meera Iyer"]}
      />
      <NotificationRow
        unread={!read.includes("2")}
        onClick={() => open("2")}
        category="Feedback"
        categoryVariant="violet"
        time="Yesterday"
        title="Feedback is due for Cloud basics"
        description="Two sessions are waiting for your rating."
      />
      <NotificationRow
        unread={!read.includes("3")}
        onClick={() => open("3")}
        category="Batch"
        categoryVariant="success"
        time="3 days ago"
        title="Your batch was approved"
        description="Data engineering, cohort 4."
      />
    </>
  )
}
```

#### NotificationRow

One notification as a clickable row: a category badge, the time and an unread dot, then a title, a description and a wrapping line of name pills. Rows sit edge to edge with a line between them, in a popover's list or a page's.

| Prop | Type | Default | Description |
|---|---|---|---|
| `category` | `ReactNode` | — | The category, shown as a Badge at the start of the top line. |
| `categoryVariant?` | `"default" \| "destructive" \| "ghost" \| "gold" \| "info" \| "link" \| "orange" \| "outline" \| "pink" \| "secondary" \| "success" \| "teal" \| "violet" \| "warning"` | `"secondary"` | The category Badge's `variant` while the row is unread; a read row's badge is always `secondary`. |
| `description?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A muted line or two under the title. |
| `pills?` | `string[]` | `none` | Names shown as small grey pills on a line of their own, wrapping as needed. |
| `time?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | When it happened, as your app writes it ("2h ago"), after the badge. |
| `title` | `ReactNode` | — | The notification's title: bold while unread, muted once read. |
| `unread?` | `boolean` | `false` | Shows the unread dot and the bold title. |
| … | | | Plus 285 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## In a popover

The same rows in a `PopoverContent` with `size="lg"`, under a `PopoverHeader`.

```tsx
import { BellIcon } from "@phosphor-icons/react/ssr"
import { Button, NotificationRow, Popover, PopoverContent, PopoverHeader, PopoverTitle, PopoverTrigger } from "@coditas-ai/sunset-ui"

export default function NotificationRowPopover() {
  return (
    <Popover>
      <PopoverTrigger>
        <Button variant="secondary" square aria-label="Notifications"><BellIcon /></Button>
      </PopoverTrigger>
      <PopoverContent size="lg" align="end">
        <PopoverHeader>
          <PopoverTitle>Notifications</PopoverTitle>
        </PopoverHeader>
        <div>
          <NotificationRow unread category="Nomination" categoryVariant="info" time="2h ago" title="Three people were nominated" pills={["Asha Rao", "Ravi Kumar", "Meera Iyer"]} />
          <NotificationRow category="Batch" categoryVariant="success" time="3 days ago" title="Your batch was approved" description="Data engineering, cohort 4." />
        </div>
      </PopoverContent>
    </Popover>
  )
}
```
