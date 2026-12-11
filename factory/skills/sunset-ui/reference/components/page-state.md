---
name: components/page-state.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/page-state.md.

# PageState

Fills the page area with a loading message or an error and its retry action.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { PageState } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `status` while loading, so the message is announced politely; `alert` on an error, announced at once.
- **Keyboard:** Tab reaches the actions.

## Loading

`state="loading"` shows a spinner above `title` (default "Loading…") and an optional `description`. It is announced as a status.

```tsx
import { PageState } from "@coditas-ai/sunset-ui"

export default function PageStateLoading() {
  return <PageState state="loading" title="Loading deals" description="This takes a few seconds." />
}
```

#### PageState

Fills the page area, centred, with either a loading message or an error. Use it in place of a page's content while it loads or when loading it failed.

| Prop | Type | Default | Description |
|---|---|---|---|
| `compact?` | `boolean` | `false` | Drops the tall minimum height (384px), for a state inside a card or a panel rather than a whole page. |
| `description?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | A line under the title. |
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Error only: the icon in the chip. Default: a warning circle. |
| `state` | `"error" \| "loading"` | — | `loading` shows a spinner above `title`; `error` shows `icon`, `title`, `description` and the actions. |
| `title?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | The message: "Loading deals…" or what went wrong. Default: `"Loading…"` or `"Something went wrong"`. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Compact

`compact` drops the tall minimum height (384px), for a state inside a card or a panel.

```tsx
import { Button, Card, CardContent, PageState } from "@coditas-ai/sunset-ui"

export default function PageStateCompact() {
  return (
    <Card size="sm">
      <CardContent>
        <PageState state="error" compact title="Couldn't load the activity" description="Check your connection.">
          <Button size="small" variant="secondary">Try again</Button>
        </PageState>
      </CardContent>
    </Card>
  )
}
```

## Error

`state="error"` shows `icon` (a warning circle by default), `title`, `description`, and its children under them: put the retry `Button` there. It is announced as an alert.

```tsx
import { Button, PageState } from "@coditas-ai/sunset-ui"

export default function PageStateError() {
  return (
    <PageState state="error" title="Deals did not load" description="The server did not answer. Check your connection and try again.">
      <Button variant="secondary" size="small">Try again</Button>
    </PageState>
  )
}
```
