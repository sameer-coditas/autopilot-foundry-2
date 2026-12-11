---
name: components/marker.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/marker.md.

# Marker

An inline label with an icon, for status or category.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Marker, MarkerContent, MarkerIcon } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content (no interactive role).
- **Keyboard:** None: nothing to operate.

## Default

With `href` it's a link.

```tsx
import { CheckCircleIcon, TagIcon } from "@phosphor-icons/react/ssr"
import { Marker, MarkerContent, MarkerIcon, Stack } from "@coditas-ai/sunset-ui"

export default function MarkerDefault() {
  return (
    <Stack direction="row" align="center" wrap gap={4}>
      <Marker>
        <MarkerIcon><CheckCircleIcon weight="duotone" /></MarkerIcon>
        <MarkerContent>Deployed</MarkerContent>
      </Marker>
      <Marker variant="border">
        <MarkerIcon><TagIcon weight="duotone" /></MarkerIcon>
        <MarkerContent>Design</MarkerContent>
      </Marker>
      <Marker variant="separator">
        <MarkerContent>Separator</MarkerContent>
      </Marker>
      <Marker href="#tag">
        <MarkerContent>A link</MarkerContent>
      </Marker>
    </Stack>
  )
}
```

#### Marker

| Prop | Type | Default | Description |
|---|---|---|---|
| `href?` | `string` | — | Render an `<a>` instead of a `<div>`, e.g. for a clickable Marker row. |
| `target?` | `string` | — | Where to open the link (e.g. `"_blank"`). Only meaningful together with `href`. |
| `variant?` | `"border" \| "default" \| "separator"` | `"default"` | `default` is a plain muted row; `separator` draws a line on each side with the content centred (e.g. a date divider in a chat); `border` adds a bottom border. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MarkerContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MarkerIcon

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
