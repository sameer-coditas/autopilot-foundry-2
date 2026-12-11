---
name: components/widget-source.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/widget-source.md.

# Widget source

How a widget gets its data: a `source` with an async `load()`, and a mock one for docs and tests.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { MockSourceOptions, WidgetSource } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A widget's loading state (a Spinner and "Loading"), or its error or empty state with a Retry button.
- **Keyboard:** Tab reaches Retry; Enter runs it.

## Default

Every widget takes a `source`: an object whose `load()` returns the widget's data. It loads once, and again when the user picks Try again in the error state. A widget that changes data (Todo) adds its own optional mutators to its source. `createMockSource` answers from memory: `delay` sets how long it takes (`Infinity` keeps a widget loading) and `fail` makes `load` reject, so the error state shows. Every widget has the same four states (loading, empty, error, ready), a `size` of `full` or `compact`, and `onChange` and `onAction` events.

```tsx
"use client"

import { CalendarCard, createMockSource } from "@coditas-ai/sunset-ui"

const source = createMockSource(
  [
    { id: "1", title: "Pipeline review", date: "2026-11-18", time: "10:00", location: "Room 2" },
    { id: "2", title: "Call with Asha", date: "2026-11-18", time: "15:30" },
  ],
  { delay: 0 }
)

export default function WidgetSourceDefault() {
  return (
    <CalendarCard size="compact" source={source} today="2026-11-18" />
  )
}
```

#### MockSourceOptions

Options for a mock source.

```ts
{ delay?: number | undefined; fail?: boolean | undefined; }
```

#### WidgetSource

What a widget needs from your data: `load()` returns the widget's data. A widget may add mutators of its own (see its props).

```ts
{ load: () => Promise<T>; }
```

#### createMockSource

A source that answers from memory, for docs and tests.

```ts
<T>(data: T, { delay, fail }?: MockSourceOptions | undefined) => WidgetSource<T>
```
