---
name: components/calendar-card.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/calendar-card.md.

# CalendarCard

A calendar in a card: a month grid with event dots and the selected day's events, or today's agenda.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { CalendarCard, CalendarAction, CalendarEvent } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A card with a heading and a list of events.
- **Keyboard:** Tab moves through its links and buttons.

## Full

A month grid with up to three dots on each day that has events, and the selected day's events under it, in time order. Today is outlined; picking a day calls `onChange` with `"YYYY-MM-DD"`; clicking an event calls `onAction`. `today` sets the day that counts as today: pass one in docs and tests so the card never changes. Events are `{ id, title, date, time?, location? }`; one without a `time` is all day.

```tsx
"use client"

import { CalendarCard, createMockSource } from "@coditas-ai/sunset-ui"

const source = createMockSource(
  [
    { id: "1", title: "Pipeline review", date: "2026-11-18", time: "10:00", location: "Room 2" },
    { id: "2", title: "Call with Asha", date: "2026-11-18", time: "15:30" },
    { id: "3", title: "Contract renewal due", date: "2026-11-18" },
    { id: "4", title: "Quarterly demo", date: "2026-11-20", time: "11:00" },
    { id: "5", title: "Team lunch", date: "2026-11-25", time: "13:00" },
  ],
  { delay: 0 }
)

export default function CalendarCardDefault() {
  return (
    <CalendarCard source={source} today="2026-11-18" />
  )
}
```

#### CalendarCard

A calendar in a card. `full` is a month grid with a dot on each day that has events and the selected day's events under it; `compact` is today's agenda. It loads its own events from `source`.

| Prop | Type | Default | Description |
|---|---|---|---|
| `onAction?` | `(action: CalendarAction) => void` | — | Called when an event is clicked: `{ type: "open", event }`. |
| `onChange?` | `(date: string) => void` | — | Called with the day (`"YYYY-MM-DD"`) when a day is picked in the month grid. |
| `range?` | `{ from: string; to: string; }` | `none` | Days to tint in the month grid, such as a trip or a sprint: `{ from: "2026-12-07", to: "2026-12-11" }`, both included. |
| `refreshable?` | `boolean` | `false` | A refresh button in the header that loads the events from `source` again. |
| `size?` | `"compact" \| "full"` | `"full"` | `full` is the month grid and the selected day's events. `compact` is today's agenda only, with no grid and no month arrows. |
| `source` | `WidgetSource<CalendarEvent[]>` | — | Where the events come from. Use `createMockSource` for docs and tests. |
| `title?` | `string` | `"Calendar"` | The card's heading. |
| `today?` | `string` | — | The day that counts as today, as `"YYYY-MM-DD"`. Pass one in docs and tests so the card never changes. Default: the browser's date. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CalendarAction

What CalendarCard reports through `onAction`.

```ts
{ type: "open"; event: CalendarEvent; }
```

#### CalendarEvent

One event on a day.

```ts
{ id: string; title: string; date: string; time?: string | undefined; location?: string | undefined; }
```

## Compact

`compact` is today's agenda only: no grid, no month arrows.

```tsx
"use client"

import { CalendarCard, createMockSource } from "@coditas-ai/sunset-ui"

const source = createMockSource(
  [
    { id: "1", title: "Pipeline review", date: "2026-11-18", time: "10:00", location: "Room 2" },
    { id: "2", title: "Call with Asha", date: "2026-11-18", time: "15:30" },
    { id: "4", title: "Quarterly demo", date: "2026-11-20", time: "11:00" },
  ],
  { delay: 0 }
)

export default function CalendarCardCompact() {
  return (
    <CalendarCard size="compact" source={source} today="2026-11-18" />
  )
}
```

## States

Loading while `load()` is pending, empty when there are no events, and an error with Try again when `load()` rejects.

```tsx
"use client"

import { CalendarCard, createMockSource } from "@coditas-ai/sunset-ui"

const loading = createMockSource([], { delay: Infinity })
const empty = createMockSource([], { delay: 0 })
const failing = createMockSource([], { delay: 0, fail: true })

export default function CalendarCardStates() {
  return (
    <>
      <CalendarCard size="compact" title="Loading" source={loading} today="2026-11-18" />
      <CalendarCard size="compact" title="Empty" source={empty} today="2026-11-18" />
      <CalendarCard size="compact" title="Error" source={failing} today="2026-11-18" />
    </>
  )
}
```

## Refresh and a range

`refreshable` adds a refresh button to the header that loads the events from `source` again. `range` tints a run of days in the month grid, such as a sprint or a trip: `{ from, to }`, both included.

```tsx
"use client"

import { CalendarCard, createMockSource } from "@coditas-ai/sunset-ui"

const source = createMockSource(
  [
    { id: "1", title: "Sprint planning", date: "2026-11-16", time: "10:00" },
    { id: "2", title: "Demo", date: "2026-11-20", time: "16:00" },
  ],
  { delay: 0 }
)

export default function CalendarCardRefresh() {
  return <CalendarCard source={source} today="2026-11-18" refreshable range={{ from: "2026-11-16", to: "2026-11-20" }} />
}
```
