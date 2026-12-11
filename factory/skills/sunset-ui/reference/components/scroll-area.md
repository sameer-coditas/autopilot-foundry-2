---
name: components/scroll-area.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/scroll-area.md.

# ScrollArea

A scrollable region with a styled scrollbar.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ScrollArea, ScrollBar } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A scrollable region.
- **Keyboard:** Its viewport takes focus, so arrows, PageUp/PageDown and Space scroll it.

## Default

Scrolls its content inside a fixed height.

```tsx
import { ScrollArea, Separator } from "@coditas-ai/sunset-ui"

const tags = Array.from({ length: 30 }, (_, i) => `v1.2.0-beta.${30 - i}`)

export default function ScrollAreaDefault() {
  return (
    <ScrollArea height={200}>
      <div style={{ padding: "var(--sunset-space-3)" }}>
        {tags.map((t) => (
          <div key={t}>
            <div style={{ fontSize: "0.8125rem" }}>{t}</div>
            <div style={{ margin: "var(--sunset-space-2) 0" }}>
              <Separator />
            </div>
          </div>
        ))}
      </div>
    </ScrollArea>
  )
}
```

#### ScrollArea

| Prop | Type | Default | Description |
|---|---|---|---|
| `height?` | `string \| number` | — | Fixed height (number = px, or any CSS length string). The viewport is 100% height/width of this element, so without height or maxHeight it has nothing to scroll within. |
| `maxHeight?` | `string \| number` | — | Maximum height, letting the area grow to fit its content up to this. |
| `scrollbar?` | `"auto" \| "hidden"` | `"auto"` | `hidden` draws no scrollbar; the area still scrolls by wheel, touch and keyboard. |
| `dir?` | `Direction` | — | — |
| `scrollHideDelay?` | `number` | — | — |
| `type?` | `"always" \| "auto" \| "hover" \| "scroll"` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ScrollBar

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | — |
| `orientation?` | `"horizontal" \| "vertical"` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Height and maxHeight

`scrollbar="hidden"` draws no scrollbar; it still scrolls (SidebarInset takes the same option for the page). `height` fixes how tall it is. `maxHeight` lets short content shrink it and makes long content scroll. Both take a number (px) or any CSS length.

```tsx
import { ScrollArea, Stack } from "@coditas-ai/sunset-ui"

const lines = (n: number) => Array.from({ length: n }, (_, i) => <p key={i} style={{ margin: "0 0 var(--sunset-space-2)" }}>Line {i + 1}</p>)
const box = { border: "1px solid var(--sunset-border)", borderRadius: "0.5rem", padding: "var(--sunset-space-2)" }
const label = { margin: "0 0 0.375rem", fontSize: "0.75rem" }

export default function ScrollAreaHeight() {
  return (
    <Stack direction="row" align="start" gap={4}>
      <div style={{ width: "11.25rem" }}>
        <p style={label}>height=&#123;120&#125;: always 120px</p>
        <div style={box}>
          <ScrollArea height={120}>{lines(12)}</ScrollArea>
        </div>
      </div>
      <div style={{ width: "11.25rem" }}>
        <p style={label}>maxHeight=&#123;120&#125;, short content: shrinks</p>
        <div style={box}>
          <ScrollArea maxHeight={120}>{lines(2)}</ScrollArea>
        </div>
      </div>
      <div style={{ width: "11.25rem" }}>
        <p style={label}>maxHeight=&#123;120&#125;, long content: scrolls</p>
        <div style={box}>
          <ScrollArea maxHeight={120}>{lines(12)}</ScrollArea>
        </div>
      </div>
    </Stack>
  )
}
```
