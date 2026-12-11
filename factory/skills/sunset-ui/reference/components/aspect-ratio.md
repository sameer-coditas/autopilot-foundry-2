---
name: components/aspect-ratio.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/aspect-ratio.md.

# AspectRatio

Keeps its content at a fixed width-to-height ratio.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { AspectRatio } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content (no interactive role).
- **Keyboard:** None: nothing to operate.

## Default

For images and video.

```tsx
import { AspectRatio } from "@coditas-ai/sunset-ui"

export default function AspectRatioDefault() {
  return (
    <AspectRatio ratio={16 / 9}>
      <div style={{ width: "100%", height: "100%", display: "grid", placeItems: "center", borderRadius: "0.75rem", background: "var(--sunset-muted)" }}>16 : 9</div>
    </AspectRatio>
  )
}
```

#### AspectRatio

| Prop | Type | Default | Description |
|---|---|---|---|
| `ratio?` | `number` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
