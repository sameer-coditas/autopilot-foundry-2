---
name: components/bubble.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/bubble.md.

# Bubble

A chat bubble for a message's text, with reactions.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Bubble, BubbleContent, BubbleGroup, BubbleReactions } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content.
- **Keyboard:** None of its own.

## Default

One look: black with white text in the light theme, white with black text in the dark theme, with a tight top-right corner. `align` sets the side.

```tsx
import { Bubble, BubbleContent, BubbleGroup, BubbleReactions } from "@coditas-ai/sunset-ui"

export default function BubbleDefault() {
  return (
    <BubbleGroup>
      <Bubble>
        <BubbleContent>Which deals are at risk this quarter?</BubbleContent>
      </Bubble>
      <Bubble align="end">
        <BubbleContent>With reactions</BubbleContent>
        <BubbleReactions>👍 2</BubbleReactions>
      </Bubble>
    </BubbleGroup>
  )
}
```

#### Bubble

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"end" \| "start"` | `"start"` | `start` sits the bubble on the left, `end` on the right (e.g. the current user's messages). Inside a Message with `align="end"` it goes right regardless. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BubbleContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BubbleGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BubbleReactions

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"end" \| "start"` | `"end"` | Which corner the reactions pin to: `start` is 12px from the bubble's left edge, `end` from its right. |
| `side?` | `"bottom" \| "top"` | `"bottom"` | Whether the reactions overlap the bubble's top or bottom edge. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
