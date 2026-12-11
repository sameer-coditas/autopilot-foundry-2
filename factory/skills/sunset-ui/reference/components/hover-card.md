---
name: components/hover-card.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/hover-card.md.

# HoverCard

A preview card shown while hovering a link or name.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { HoverCard, HoverCardContent, HoverCardTrigger } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `HoverCardContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** Supplementary content on hover or focus.
- **Keyboard:** Focus on the trigger opens it; Escape closes.
- **Notes:** Never put the only copy of information or a control in it.

## Default

For sighted pointer users; don't put essential content in it.

```tsx
import { Avatar, AvatarFallback, HoverCard, HoverCardContent, HoverCardTrigger, Stack } from "@coditas-ai/sunset-ui"

export default function HoverCardDefault() {
  return (
    <HoverCard>
      <HoverCardTrigger href="#ada">@ada</HoverCardTrigger>
      <HoverCardContent>
        <Stack direction="row" gap={3}>
          <Avatar>
            <AvatarFallback>AL</AvatarFallback>
          </Avatar>
          <div>
            <strong>Ada Lovelace</strong>
            <p style={{ margin: "var(--sunset-space-1) 0 0" }}>Wrote the first published algorithm.</p>
          </div>
        </Stack>
      </HoverCardContent>
    </HoverCard>
  )
}
```

#### HoverCard

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `closeDelay?` | `number` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |
| `openDelay?` | `number` | — | — |

#### HoverCardContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | Event handler called when the escape key is down. Can be prevented. |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | Event handler called when the focus moves outside of the `HoverCard`. Can be prevented. |
| `onInteractOutside?` | `(event: FocusOutsideEvent \| PointerDownOutsideEvent) => void` | — | Event handler called when an interaction happens outside the `HoverCard`. Specifically, when a `pointerdown` event happens outside or focus moves outside of it. Can be prevented. |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | Event handler called when the a `pointerdown` event happens outside of the `HoverCard`. Can be prevented. |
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
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### HoverCardTrigger

Documented exception to decision 4 ("triggers accept children only") — do not seal this the way Dialog/Popover/Sheet/Tooltip/DropdownMenu/ AlertDialog/Drawer triggers were sealed. Those are all *clickable controls* — the risk decision 4 guards against is a consumer using `asChild` to make an arbitrary, unstyled element clickable-as-trigger, bypassing the "no styling API" boundary. HoverCardTrigger is a *passive* trigger (hover, not click) over existing content — a username, an avatar, a piece of text a consumer already renders for its own reasons — not a control being constructed. There is nothing to construct here for `asChild` to bypass. Keeps `className`/`style`/`asChild` structurally (via `React.ComponentProps`, not `Sealed<...>`) on purpose. See ContextMenuTrigger for the same reasoning, and CONTRIBUTING.md.

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
