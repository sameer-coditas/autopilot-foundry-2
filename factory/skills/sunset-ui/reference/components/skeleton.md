---
name: components/skeleton.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/skeleton.md.

# Skeleton

A pulsing placeholder while content loads.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Skeleton } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A placeholder with no text, so nothing is read.
- **Keyboard:** None.
- **Notes:** Mark the region that is loading with `aria-busy`, or say "Loading" in text.

## Default

Shape it with your own wrapper's size.

```tsx
import { Skeleton, Stack } from "@coditas-ai/sunset-ui"

export default function SkeletonDefault() {
  return (
    <Stack direction="row" align="center" gap={4}>
      <div style={{ width: "3rem", height: "3rem", borderRadius: "50%", overflow: "hidden" }}>
        <Skeleton />
      </div>
      <Stack gap={2}>
        <div style={{ width: "13.75rem", height: "1rem" }}><Skeleton /></div>
        <div style={{ width: "10rem", height: "1rem" }}><Skeleton /></div>
      </Stack>
    </Stack>
  )
}
```

#### Skeleton

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
