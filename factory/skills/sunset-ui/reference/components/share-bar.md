---
name: components/share-bar.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/share-bar.md.

# ShareBar

One bar split into parts, each as wide as its share of the whole, with a legend.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ShareBar, ShareBarSegment } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `img` named by its `aria-label`: the shares in words.
- **Keyboard:** None.

## Default

Each segment's width is its `value` divided by the sum of all values, in any unit. `tone` colours it with the status colours (`success`, `info`, `warning`), `muted` or the foreground colour. Segments with a value of 0 are left out. `legend={false}` hides the legend.

```tsx
import { ShareBar } from "@coditas-ai/sunset-ui"

export default function ShareBarDefault() {
  return (
    <ShareBar
      segments={[
        { label: "Won", value: 18, tone: "success" },
        { label: "In progress", value: 12, tone: "info" },
        { label: "Stalled", value: 5, tone: "warning" },
        { label: "Lost", value: 7, tone: "muted" },
      ]}
    />
  )
}
```

#### ShareBar

One solid bar split into parts, each as wide as its share of the whole, with a legend of dot, name and value. A share of a whole, not progress: use Progress for that.

| Prop | Type | Default | Description |
|---|---|---|---|
| `format?` | `(value: number, segment: ShareBarSegment) => ReactNode` | — | Writes a value in the legend, such as a currency or a percentage. Default: the number as given. |
| `legend?` | `boolean` | `true` | Shows the legend under the bar. |
| `segments` | `ShareBarSegment[]` | — | The parts, in order. Parts with a value of 0 or less are left out. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ShareBarSegment

```ts
{ label: string; value: number; tone?: "default" | "destructive" | "info" | "muted" | "success" | "warning" | undefined; }
```

## Formatted values

`format` writes each value in the legend, such as a currency or a percentage. `tone="destructive"` colours a part red, for an overdue or failed share.

```tsx
import { ShareBar } from "@coditas-ai/sunset-ui"

export default function ShareBarFormat() {
  return (
    <ShareBar
      segments={[
        { label: "Paid", value: 42, tone: "success" },
        { label: "Due", value: 18, tone: "warning" },
        { label: "Overdue", value: 6, tone: "destructive" },
      ]}
      format={(v) => `$${v}k`}
    />
  )
}
```
