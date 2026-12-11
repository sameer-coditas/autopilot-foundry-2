---
name: components/thinking-line.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/thinking-line.md.

# ThinkingLine

What an assistant shows while its answer is on the way: a small orb and a shimmering line that steps through what it is doing.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ThinkingLine } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `status` (`aria-live="polite"`): the step text is announced as it changes.
- **Keyboard:** None.

## Default

The line steps through `lines` over 5 seconds and holds on the last one. With reduced motion it is plain muted text.

```tsx
import { ThinkingLine, Stack } from "@coditas-ai/sunset-ui"

export default function ThinkingLineDefault() {
  return (
    <Stack gap={4}>
      <ThinkingLine />
      <ThinkingLine lines={["Searching the pipeline…", "Counting what is at risk…"]} />
    </Stack>
  )
}
```

#### ThinkingLine

What an assistant shows while its answer is on the way: a small working orb beside one line of text that shimmers and steps through `lines`. The steps are not real progress, just a plausible trace; it reaches the last line after 5 seconds and stays there. Announced politely to screen readers.

| Prop | Type | Default | Description |
|---|---|---|---|
| `lines?` | `string[]` | — | The lines to step through, in order. Default: four lines about reading records and putting the answer together. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
