---
name: components/empty.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/empty.md.

# Empty

The placeholder shown when there's nothing to show yet.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Empty, EmptyContent, EmptyDescription, EmptyHeader, EmptyMedia, EmptyTitle } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content (no interactive role).
- **Keyboard:** None: nothing to operate.

## Default

An icon, a title, a description and an action.

```tsx
import { TrayIcon } from "@phosphor-icons/react/ssr"
import { Button, Empty, EmptyContent, EmptyDescription, EmptyHeader, EmptyMedia, EmptyTitle } from "@coditas-ai/sunset-ui"

export default function EmptyDefault() {
  return (
    <Empty>
      <EmptyHeader>
        <EmptyMedia variant="icon"><TrayIcon weight="duotone" /></EmptyMedia>
        <EmptyTitle>No messages yet</EmptyTitle>
        <EmptyDescription>When someone writes to you, it shows up here.</EmptyDescription>
      </EmptyHeader>
      <EmptyContent>
        <Button>Write a message</Button>
      </EmptyContent>
    </Empty>
  )
}
```

#### Empty

| Prop | Type | Default | Description |
|---|---|---|---|
| `variant?` | `"dashed" \| "default"` | — | `dashed`: a 1px dashed border on the muted fill, for a drop area or a slot to fill. Default: `"default"` (no border). |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### EmptyContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### EmptyDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### EmptyHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### EmptyMedia

| Prop | Type | Default | Description |
|---|---|---|---|
| `tone?` | `"destructive" \| "muted" \| "primary" \| "success" \| "warning"` | `"muted"` | The `icon` chip's colours: `muted`, `primary`, `success`, `warning` or `destructive`. |
| `variant?` | `"default" \| "icon"` | `"default"` | `default` shows the media as is (e.g. an illustration); `icon` puts it in a 32px muted rounded square. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### EmptyTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"default" \| "lg"` | `"default"` | `default` is 16px; `lg` is one step up the type scale (18px), for an empty state that fills a page or a drop area. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Dashed, large title and tone

`variant="dashed"` draws a 1px dashed border on the muted fill, for a drop area or a slot to fill. `size="lg"` on EmptyTitle is one step up (18px). `tone` on an icon EmptyMedia colours its chip: `muted` (the default), `primary`, `success`, `warning` or `destructive`.

```tsx
import { FileArrowUpIcon } from "@phosphor-icons/react/ssr"
import { Button, Empty, EmptyContent, EmptyDescription, EmptyHeader, EmptyMedia, EmptyTitle } from "@coditas-ai/sunset-ui"

export default function EmptyDashed() {
  return (
    <Empty variant="dashed">
      <EmptyHeader>
        <EmptyMedia variant="icon" tone="primary"><FileArrowUpIcon weight="duotone" /></EmptyMedia>
        <EmptyTitle size="lg">Add your whitepaper</EmptyTitle>
        <EmptyDescription>A PDF or a Word file, up to 20 MB.</EmptyDescription>
      </EmptyHeader>
      <EmptyContent>
        <Button variant="secondary">Browse</Button>
      </EmptyContent>
    </Empty>
  )
}
```
