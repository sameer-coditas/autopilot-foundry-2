---
name: components/event-calendar.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/event-calendar.md.

# EventCalendar

A schedule: a month grid with event pills, or a week against an hour axis.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { EventCalendar, EventCalendarEvent, EventCalendarTone, EventCalendarView } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Month: a `grid` of days; week and day: day headers and event buttons. Events are named by their visible text.
- **Keyboard:** Arrows move by day and week; PageUp/PageDown by month; Home/End to the week's ends; Enter selects the day; Tab reaches the events.

## Month

Each day lists its events as pills (start time and title), coloured by `tone`: `info` (the default), `success`, `warning`, `violet`, `gold`, `orange`, `teal` or `pink`. Give events of one kind the same tone. After three pills a "+N more" link calls `onDaySelect`, as clicking a day does; `selectedDate` marks the day the app has selected. Arrow keys move between days (Page Up and Page Down by month, Home and End to the ends of the week), and the header holds Today, previous/next and the Month/Week switch. Events are `{ id, title, start, end, tone? }` with local `"YYYY-MM-DDTHH:mm"` times; pass `today` in docs and tests so the calendar never changes.

```tsx
"use client"

import * as React from "react"
import { EventCalendar } from "@coditas-ai/sunset-ui"

const events = [
  { id: "1", title: "React fundamentals", start: "2026-12-01T10:00", end: "2026-12-01T12:00", tone: "info" as const },
  { id: "2", title: "Design review", start: "2026-12-02T09:30", end: "2026-12-02T10:30", tone: "violet" as const },
  { id: "3", title: "React fundamentals", start: "2026-12-03T10:00", end: "2026-12-03T12:00", tone: "info" as const },
  { id: "4", title: "Leadership circle", start: "2026-12-03T13:00", end: "2026-12-03T14:00", tone: "teal" as const },
  { id: "5", title: "Security basics", start: "2026-12-03T15:00", end: "2026-12-03T16:00", tone: "orange" as const },
  { id: "6", title: "Mentor hour", start: "2026-12-03T17:00", end: "2026-12-03T18:00", tone: "pink" as const },
  { id: "7", title: "Quarterly demo", start: "2026-12-09T11:00", end: "2026-12-09T12:30", tone: "gold" as const },
  { id: "8", title: "Security basics", start: "2026-12-15T15:00", end: "2026-12-15T16:00", tone: "orange" as const },
  { id: "9", title: "Leadership circle", start: "2026-12-17T13:00", end: "2026-12-17T14:00", tone: "teal" as const },
]

export default function EventCalendarMonth() {
  const [selected, setSelected] = React.useState<string | null>("2026-12-03")
  return (
    <EventCalendar
      events={events}
      today="2026-12-02"
      defaultDate="2026-12-02"
      selectedDate={selected}
      onDaySelect={(day) => setSelected(day === selected ? null : day)}
    />
  )
}
```

#### EventCalendar

A schedule: a month grid where each day lists its events as tone-coloured pills (three, then "+N more"), or a week of seven days against an hour axis with events placed by time and overlapping events side by side. A header holds Today, previous/next, the range on show and a Month/Week switch. Arrow keys move between days. The app passes the events; it can control the view and the date or leave them to the calendar.

| Prop | Type | Default | Description |
|---|---|---|---|
| `date?` | `string` | — | The day the calendar is on (`"YYYY-MM-DD"`), when the app controls it. Its month or week is shown, and it holds the keyboard's place. |
| `defaultDate?` | `string` | `today` | The first day when the calendar controls it. |
| `defaultView?` | `EventCalendarView` | `"month"` | The first view when the calendar controls it. |
| `events` | `EventCalendarEvent[]` | — | The events to show. Pass the ones for the range on show (or more); each sits on its start day. |
| `loading?` | `boolean` | `false` | Shows a spinner beside the range while the app fetches events. |
| `onDateChange?` | `(date: string) => void` | — | Called with the new day (`"YYYY-MM-DD"`) when arrows, the header's previous/next or Today move it. Fetch the new range's events here. |
| `onDaySelect?` | `(date: string) => void` | — | Called with a day (`"YYYY-MM-DD"`) when it is clicked, or its "+N more" is. |
| `onEventClick?` | `(event: EventCalendarEvent) => void` | — | Called with an event when its pill or block is clicked. |
| `onViewChange?` | `(view: EventCalendarView) => void` | — | Called with the new view when the Month/Week/Day switch is used. |
| `selectedDate?` | `string` | — | The day shown as selected (`"YYYY-MM-DD"`). The app sets it, usually from `onDaySelect`. |
| `selectedEventId?` | `string` | — | The event shown as selected (a ring), by `id`. |
| `today?` | `string` | — | The day that counts as today (`"YYYY-MM-DD"`). Pass one in docs and tests so the calendar never changes. Default: the browser's date. |
| `view?` | `EventCalendarView` | — | The view, when the app controls it. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### EventCalendarEvent

One event on the calendar.

```ts
{ id: string; title: string; start: string; end: string; tone?: EventCalendarTone | undefined; }
```

#### EventCalendarTone

An event's colour: one of Sunset's tinted tones.

```ts
"gold" | "info" | "orange" | "pink" | "success" | "teal" | "violet" | "warning"
```

#### EventCalendarView

`month` is a grid of days with event pills; `week` is seven days against an hour axis; `day` is one day against it.

```ts
"day" | "month" | "week"
```

## Week

`view="week"` shows Monday to Sunday against an hour axis from 7 AM to 10 PM. Each event is a block placed by its start and end; events that overlap sit side by side. Clicking a block calls `onEventClick`; `selectedEventId` rings it. `view`/`onViewChange` and `date`/`onDateChange` control the calendar from the app (fetch the new range's events in `onDateChange`); `defaultView` and `defaultDate` leave it to the calendar. `loading` shows a spinner beside the range.

```tsx
"use client"

import * as React from "react"
import { EventCalendar } from "@coditas-ai/sunset-ui"

const events = [
  { id: "1", title: "React fundamentals", start: "2026-12-01T09:00", end: "2026-12-01T11:00", tone: "info" as const },
  { id: "2", title: "Design review", start: "2026-12-02T09:30", end: "2026-12-02T10:30", tone: "violet" as const },
  { id: "3", title: "Leadership circle", start: "2026-12-02T10:00", end: "2026-12-02T11:30", tone: "teal" as const },
  { id: "4", title: "Mentor hour", start: "2026-12-02T10:30", end: "2026-12-02T11:00", tone: "pink" as const },
  { id: "5", title: "Security basics", start: "2026-12-03T14:00", end: "2026-12-03T15:30", tone: "orange" as const },
  { id: "6", title: "Quarterly demo", start: "2026-12-04T11:00", end: "2026-12-04T12:30", tone: "gold" as const },
]

export default function EventCalendarWeek() {
  const [picked, setPicked] = React.useState<string | null>(null)
  return (
    <EventCalendar
      events={events}
      today="2026-12-02"
      defaultDate="2026-12-02"
      defaultView="week"
      selectedEventId={picked}
      onEventClick={(event) => setPicked(event.id)}
    />
  )
}
```

## Day

`view="day"` (or Day in the switch) shows one day against the hour axis. It has no minimum width, so it fits a phone; the arrows move a day at a time.

```tsx
"use client"

import { EventCalendar } from "@coditas-ai/sunset-ui"

const events = [
  { id: "1", title: "Design review", start: "2026-12-02T09:30", end: "2026-12-02T10:30", tone: "violet" as const },
  { id: "2", title: "Leadership circle", start: "2026-12-02T10:00", end: "2026-12-02T11:30", tone: "teal" as const },
  { id: "3", title: "Security basics", start: "2026-12-02T14:00", end: "2026-12-02T15:30", tone: "orange" as const },
]

export default function EventCalendarDay() {
  return <EventCalendar events={events} today="2026-12-02" defaultDate="2026-12-02" defaultView="day" />
}
```
