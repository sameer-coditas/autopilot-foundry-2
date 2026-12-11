---
name: components/stack.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/stack.md.

# Stack

Lines up its children in a row or a column, with a gap from the spacing scale.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Stack, SunsetSpace } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content (no interactive role).
- **Keyboard:** None: nothing to operate.

## Default

`direction`, `gap`, `align`, `justify` and `wrap`.

```tsx
import { Badge, Button, Stack } from "@coditas-ai/sunset-ui"

export default function StackDefault() {
  return (
    <Stack gap={6}>
      <Stack direction="row" gap={2} align="center">
        <Badge>Draft</Badge>
        <Badge variant="secondary">3 reviewers</Badge>
      </Stack>
      <Stack direction="row" gap={2} justify="between" align="center">
        <span>Quarterly report</span>
        <Button size="small">Open</Button>
      </Stack>
    </Stack>
  )
}
```

#### Stack

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"center" \| "end" \| "start" \| "stretch"` | `"stretch"` | Alignment across the direction. |
| `direction?` | `"column" \| "row"` | `"column"` | `column` stacks top to bottom, `row` left to right. |
| `gap?` | `SunsetSpace` | — | Space between the children, a step of the spacing scale (`--sunset-space-*`). Default: `4`, or `3` (12px) when the children are Cards. |
| `justify?` | `"between" \| "center" \| "end" \| "start"` | `"start"` | Alignment along the direction. |
| `wrap?` | `boolean` | `false` | Let the children wrap onto more lines when they don't fit. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SunsetSpace

A step of the spacing scale (`--sunset-space-*`), as a number: `4` is `--sunset-space-4`. `0` is no space.

```ts
0 | 1 | 2 | 4 | 3 | 6 | 12 | 8
```
