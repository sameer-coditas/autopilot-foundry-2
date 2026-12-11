---
name: components/context-menu.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/context-menu.md.

# ContextMenu

A menu that opens on right-click.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ContextMenu, ContextMenuCheckboxItem, ContextMenuContent, ContextMenuGroup, ContextMenuItem, ContextMenuLabel, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `ContextMenuContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `menu` with `menuitem`, `menuitemcheckbox` and `menuitemradio`; submenus open from a `menuitem` with `aria-haspopup`.
- **Keyboard:** ArrowDown/ArrowUp move (wrapping); Home/End jump; Enter or Space activates; ArrowRight opens a submenu and ArrowLeft closes it; typing a letter jumps to an item; Escape closes and returns focus to the trigger.
- **Notes:** It opens on right-click or the context-menu key over a focusable trigger. Keep every action reachable another way too.

## Default

Same parts as DropdownMenu, opened from an area instead of a button.

```tsx
import { ContextMenu, ContextMenuContent, ContextMenuItem, ContextMenuSeparator, ContextMenuShortcut, ContextMenuTrigger } from "@coditas-ai/sunset-ui"

export default function ContextMenuDefault() {
  return (
    <ContextMenu>
      <ContextMenuTrigger>
        <div style={{ display: "grid", placeItems: "center", width: "17.5rem", height: "8.75rem", border: "1px dashed var(--sunset-border)", borderRadius: "0.75rem" }}>
          Right-click here
        </div>
      </ContextMenuTrigger>
      <ContextMenuContent>
        <ContextMenuItem>
          Back <ContextMenuShortcut>⌘[</ContextMenuShortcut>
        </ContextMenuItem>
        <ContextMenuItem>Reload</ContextMenuItem>
        <ContextMenuSeparator />
        <ContextMenuItem variant="destructive">Delete</ContextMenuItem>
      </ContextMenuContent>
    </ContextMenu>
  )
}
```

#### ContextMenu

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `dir?` | `Direction` | — | — |
| `modal?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### ContextMenuCheckboxItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `checked?` | `CheckedState` | — | — |
| `disabled?` | `boolean` | — | — |
| `onCheckedChange?` | `(checked: boolean) => void` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| `textValue?` | `string` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `loop?` | `boolean` | — | Whether keyboard navigation should loop around |
| `onCloseAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on close. Can be prevented. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | — |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | — |
| `onInteractOutside?` | `(event: FocusOutsideEvent \| PointerDownOutsideEvent) => void` | — | — |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | — |
| `alignOffset?` | `number` | — | — |
| `arrowPadding?` | `number` | — | — |
| `avoidCollisions?` | `boolean` | — | — |
| `collisionBoundary?` | `Element \| Boundary[]` | — | — |
| `collisionPadding?` | `number \| Partial<Record<"bottom" \| "left" \| "right" \| "top", number>>` | — | — |
| `hideWhenDetached?` | `boolean` | — | — |
| `sticky?` | `"always" \| "partial"` | — | — |
| `updatePositionStrategy?` | `"always" \| "optimized"` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `variant?` | `"default" \| "destructive"` | `"default"` | `destructive` colours the item for dangerous actions (e.g. Delete). |
| `disabled?` | `boolean` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| `textValue?` | `string` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuLabel

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the label to line up with items that have a leading icon. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuRadioGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `onValueChange?` | `(value: string) => void` | — | — |
| `value?` | `string` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuRadioItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `disabled?` | `boolean` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| `textValue?` | `string` | — | — |
| `value` | `string` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuShortcut

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuSub

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### ContextMenuSubContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `AlignSubContent` | `start` | Controls the direction the subcontent appears from its anchor menu item |
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `loop?` | `boolean` | — | Whether keyboard navigation should loop around |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | — |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | — |
| `onInteractOutside?` | `(event: FocusOutsideEvent \| PointerDownOutsideEvent) => void` | — | — |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | — |
| `alignOffset?` | `number` | — | — |
| `arrowPadding?` | `number` | — | — |
| `avoidCollisions?` | `boolean` | — | — |
| `collisionBoundary?` | `Element \| Boundary[]` | — | — |
| `collisionPadding?` | `number \| Partial<Record<"bottom" \| "left" \| "right" \| "top", number>>` | — | — |
| `hideWhenDetached?` | `boolean` | — | — |
| `sideOffset?` | `number` | — | — |
| `sticky?` | `"always" \| "partial"` | — | — |
| `updatePositionStrategy?` | `"always" \| "optimized"` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuSubTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `disabled?` | `boolean` | — | — |
| `textValue?` | `string` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ContextMenuTrigger

Documented exception to decision 4 — see HoverCardTrigger for the full reasoning (hover-card.tsx). ContextMenuTrigger is the same case: a passive trigger (right-click) over a region of existing content, not a clickable control being constructed, so decision 4's risk doesn't apply. Keeps `className`/`style`/`asChild` structurally on purpose — this is also why it forwards a `className` of its own below, unlike a sealed component. See CONTRIBUTING.md.

| Prop | Type | Default | Description |
|---|---|---|---|
| `disabled?` | `boolean` | — | — |
| … | | | Plus 280 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
