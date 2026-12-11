---
name: components/todo.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/todo.md.

# Todo

A to-do list in a card: add a task, check it off, delete it.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Todo, TodoAction, TodoSource, TodoTask } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A card with a heading and a list of `checkbox`es, each named by its task.
- **Keyboard:** Tab moves between tasks; Space toggles.

## Full

`full` has the add field and a delete button on each task, and counts the tasks done. A change shows at once; if the source's mutator rejects, it is undone and a message appears. `createMockTodoSource` is a source for docs and tests.

```tsx
"use client"

import { Todo, createMockTodoSource } from "@coditas-ai/sunset-ui"

const source = createMockTodoSource(
  [
    { id: "1", title: "Send the quote to Asha", done: false },
    { id: "2", title: "Book the review room", done: true },
    { id: "3", title: "Update the pipeline", done: false },
  ],
  { delay: 0 }
)

export default function TodoDefault() {
  return (
    <Todo source={source} />
  )
}
```

#### Todo

A small to-do list in a card: add a task, check it off, delete it. It loads its own tasks from `source`.

| Prop | Type | Default | Description |
|---|---|---|---|
| `onAction?` | `(action: TodoAction) => void` | — | Called after a task is added, checked or unchecked, or deleted. |
| `onChange?` | `(tasks: TodoTask[]) => void` | — | Called with all the tasks after each change. |
| `size?` | `"compact" \| "full"` | `"full"` | `full` has the add field and a delete button on each task. `compact` shows the first five tasks, with check boxes only. |
| `source` | `TodoSource` | — | Where the tasks come from and where changes are saved. See `TodoSource`; `createMockTodoSource` is one for docs and tests. |
| `title?` | `string` | `"Tasks"` | The card's heading. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TodoAction

What Todo reports through `onAction`.

```ts
{ type: "add" | "remove" | "toggle"; task: TodoTask; }
```

#### TodoSource

Where Todo's tasks come from. Each mutator is optional: without one, that change is kept in the widget only. A mutator that rejects undoes the change.

```ts
WidgetSource<TodoTask[]> & { add?: ((title: string) => Promise<TodoTask>) | undefined; toggle?: ((id: string, done: boolean) => Promise<void>) | undefined; remove?: ((id: string) => Promise<void>) | undefined; }
```

#### TodoTask

One task.

```ts
{ id: string; title: string; done: boolean; }
```

#### createMockTodoSource

A Todo source that keeps its tasks in memory, for docs and tests.

```ts
(tasks: TodoTask[], options?: MockSourceOptions | undefined) => TodoSource
```

## Compact

`compact` shows the first five tasks with check boxes only: no add field and no delete.

```tsx
"use client"

import { Todo, createMockTodoSource } from "@coditas-ai/sunset-ui"

const source = createMockTodoSource(
  [
    { id: "1", title: "Send the quote to Asha", done: false },
    { id: "2", title: "Book the review room", done: true },
    { id: "3", title: "Update the pipeline", done: false },
  ],
  { delay: 0 }
)

export default function TodoCompact() {
  return (
    <Todo size="compact" source={source} />
  )
}
```

## States

Loading while `load()` is pending, empty when there are no tasks, and an error with Try again when `load()` rejects.

```tsx
"use client"

import { Todo, createMockTodoSource } from "@coditas-ai/sunset-ui"

const loading = createMockTodoSource([], { delay: Infinity })
const empty = createMockTodoSource([], { delay: 0 })
const failing = createMockTodoSource([], { delay: 0, fail: true })

export default function TodoStates() {
  return (
    <>
      <Todo size="compact" title="Loading" source={loading} />
      <Todo size="compact" title="Empty" source={empty} />
      <Todo size="compact" title="Error" source={failing} />
    </>
  )
}
```
