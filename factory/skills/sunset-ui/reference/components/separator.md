---
name: components/separator.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/separator.md.

# Separator

A thin line between groups of content.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Separator } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `separator`, or hidden from screen readers when decorative (the default).
- **Keyboard:** None.

## Default

Horizontal or vertical.

```tsx
import { Separator } from "@coditas-ai/sunset-ui"

export default function SeparatorDefault() {
  return (
    <>
      <p style={{ margin: 0 }}>Sunset UI</p>
      <div style={{ margin: "var(--sunset-space-3) 0" }}>
        <Separator />
      </div>
      <div style={{ display: "flex", alignItems: "center", gap: "var(--sunset-space-3)", height: "1.25rem" }}>
        <span>Docs</span>
        <Separator orientation="vertical" />
        <span>Source</span>
        <Separator orientation="vertical" />
        <span>Blog</span>
      </div>
    </>
  )
}
```

#### Separator

| Prop | Type | Default | Description |
|---|---|---|---|
| `decorative?` | `boolean` | — | Whether or not the component is purely decorative. When true, accessibility-related attributes are updated so that that the rendered element is removed from the accessibility tree. |
| `orientation?` | `"horizontal" \| "vertical"` | — | Either `vertical` or `horizontal`. Defaults to `horizontal`. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
