---
name: components/tooltip.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/tooltip.md.

# Tooltip

A short label that appears on hover or focus.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Tooltip, TooltipContent, TooltipProvider, TooltipTrigger } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `TooltipContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `tooltip`, referenced by the trigger's `aria-describedby`.
- **Keyboard:** Shows on focus and hover; Escape hides it.
- **Notes:** A disabled trigger is wrapped so the tooltip still opens from the keyboard.

## Default

SunsetProvider already provides the TooltipProvider it needs. Outside one (an app's own unit tests), Tooltip brings its own.

```tsx
import { PlusIcon } from "@phosphor-icons/react/ssr"
import { Button, Kbd, Tooltip, TooltipContent, TooltipTrigger } from "@coditas-ai/sunset-ui"

export default function TooltipDefault() {
  return (
    <Tooltip>
      <TooltipTrigger>
        <Button variant="secondary" square aria-label="Add to library">
          <PlusIcon />
        </Button>
      </TooltipTrigger>
      <TooltipContent>
        Add to library <Kbd>A</Kbd>
      </TooltipContent>
    </Tooltip>
  )
}
```

#### Tooltip

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `delayDuration?` | `number` | — | The duration from when the pointer enters the trigger until the tooltip gets opened. This will override the prop with the same name passed to Provider. |
| `disableHoverableContent?` | `boolean` | — | When `true`, trying to hover the content will result in the tooltip closing as the pointer leaves the trigger. |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### TooltipContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"default" \| "lg"` | `"default"` | `default` is up to 320px wide; `lg` is up to 480px and at most 320px tall, scrolling inside, for a long comment or a list. Either way long words and addresses wrap and line breaks in the text are kept. |
| `variant?` | `"default" \| "light"` | `"default"` | `default` is a dark bubble (the page's text colour). `light` is a tinted bubble with the page's text colour, a soft shadow and a thin outline, for longer or quieter notes; it keeps its contrast in dark mode. |
| `aria-label?` | `string` | — | A more descriptive label for accessibility purpose |
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | Event handler called when the escape key is down. Can be prevented. |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | Event handler called when the a `pointerdown` event happens outside of the `Tooltip`. Can be prevented. |
| `align?` | `"center" \| "end" \| "start"` | — | — |
| `alignOffset?` | `number` | — | — |
| `arrowPadding?` | `number` | — | — |
| `avoidCollisions?` | `boolean` | — | — |
| `collisionBoundary?` | `Element \| Boundary[]` | — | — |
| `collisionPadding?` | `number \| Partial<Record<"bottom" \| "left" \| "right" \| "top", number>>` | — | — |
| `hideWhenDetached?` | `boolean` | — | — |
| `side?` | `"bottom" \| "left" \| "right" \| "top"` | — | — |
| `sideOffset?` | `number` | — | — |
| `sticky?` | `"always" \| "partial"` | — | — |
| `updatePositionStrategy?` | `"always" \| "optimized"` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TooltipProvider

| Prop | Type | Default | Description |
|---|---|---|---|
| `children` | `ReactNode` | — | — |
| `delayDuration?` | `number` | — | The duration from when the pointer enters the trigger until the tooltip gets opened. |
| `disableHoverableContent?` | `boolean` | — | When `true`, trying to hover the content will result in the tooltip closing as the pointer leaves the trigger. |
| `skipDelayDuration?` | `number` | — | How much time a user has to enter another trigger without incurring a delay again. |

#### TooltipTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `merge?` | `boolean` | `false` | Put the tooltip on the one child itself, whatever it is (an icon, text, a table cell's content, your own button), instead of wrapping a child that isn't a Sunset control in a button of its own. No extra element, role or tab stop. The child must take a ref and its props, and for keyboard users it should be focusable. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## On any element

`merge` on TooltipTrigger puts the tooltip on its one child, whatever it is: truncated text in a table cell, an icon, your own button. No button is added around it, so the cell keeps its role and gains no tab stop of its own. Make the child focusable (`tabIndex={0}`) if keyboard users need the tooltip.

```tsx
import { Tooltip, TooltipContent, TooltipTrigger } from "@coditas-ai/sunset-ui"

export default function TooltipMerge() {
  return (
    <Tooltip>
      <TooltipTrigger merge>
        <span tabIndex={0} style={{ display: "block", overflow: "hidden", textOverflow: "ellipsis", whiteSpace: "nowrap" }}>
          Quarterly revenue by region and channel
        </span>
      </TooltipTrigger>
      <TooltipContent>Quarterly revenue by region and channel</TooltipContent>
    </Tooltip>
  )
}
```

## On a disabled button

A disabled Button can't be hovered or focused, so TooltipTrigger wraps it in a focusable element of its own: the tooltip that says why it's disabled still opens.

```tsx
import { Button, Tooltip, TooltipContent, TooltipTrigger } from "@coditas-ai/sunset-ui"

export default function TooltipDisabled() {
  return (
    <Tooltip>
      <TooltipTrigger>
        <Button disabled>Publish</Button>
      </TooltipTrigger>
      <TooltipContent>Add a title first</TooltipContent>
    </Tooltip>
  )
}
```

## Long content

`size="lg"` on TooltipContent is up to 480px wide and 320px tall, scrolling inside, for a long comment or a list. Every tooltip wraps long words and addresses and keeps line breaks in its text.

```tsx
import { Button, Tooltip, TooltipContent, TooltipTrigger } from "@coditas-ai/sunset-ui"

export default function TooltipSize() {
  return (
    <Tooltip>
      <TooltipTrigger>
        <Button variant="secondary">Reviewer comment</Button>
      </TooltipTrigger>
      <TooltipContent size="lg">
        {"Strong quarter: shipped the billing rewrite on time.\nAsk: pair more with the new joiners.\nEmail: priya.sharma.engineering-lead@northwind.example"}
      </TooltipContent>
    </Tooltip>
  )
}
```

## Light

`variant="light"` on TooltipContent is a tinted bubble with the page's text colour, a soft shadow and a thin outline, for quieter or longer notes. It keeps its contrast in dark mode. Works with either `size`.

```tsx
import { Button, Tooltip, TooltipContent, TooltipTrigger } from "@coditas-ai/sunset-ui"

export default function TooltipLight() {
  return (
    <Tooltip>
      <TooltipTrigger>
        <Button variant="secondary">Finding details</Button>
      </TooltipTrigger>
      <TooltipContent variant="light" size="lg">
        {"The vendor's tax certificate expired on 30 November.\nUpload a renewed one before the next invoice run."}
      </TooltipContent>
    </Tooltip>
  )
}
```
