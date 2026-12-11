---
name: components/menubar.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/menubar.md.

# Menubar

A row of menus, like an application's menu bar.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Menubar, MenubarCheckboxItem, MenubarContent, MenubarGroup, MenubarItem, MenubarLabel, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `MenubarContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `menubar` of `menuitem` triggers, each opening a `menu`.
- **Keyboard:** ArrowLeft/ArrowRight move between menus; ArrowDown or Enter opens one; then as a menu; Escape returns to its trigger.

## Default

Arrow keys move between menus.

```tsx
import { Menubar, MenubarContent, MenubarItem, MenubarMenu, MenubarSeparator, MenubarShortcut, MenubarTrigger } from "@coditas-ai/sunset-ui"

export default function MenubarDefault() {
  return (
    <Menubar>
      <MenubarMenu>
        <MenubarTrigger>File</MenubarTrigger>
        <MenubarContent>
          <MenubarItem>
            New tab <MenubarShortcut>⌘T</MenubarShortcut>
          </MenubarItem>
          <MenubarItem>New window</MenubarItem>
          <MenubarSeparator />
          <MenubarItem>Print</MenubarItem>
        </MenubarContent>
      </MenubarMenu>
      <MenubarMenu>
        <MenubarTrigger>Edit</MenubarTrigger>
        <MenubarContent>
          <MenubarItem>Undo</MenubarItem>
          <MenubarItem>Redo</MenubarItem>
        </MenubarContent>
      </MenubarMenu>
    </Menubar>
  )
}
```

#### Menubar

| Prop | Type | Default | Description |
|---|---|---|---|
| `defaultValue?` | `string` | — | — |
| `dir?` | `Direction` | — | — |
| `loop?` | `boolean` | — | — |
| `onValueChange?` | `(value: string) => void` | — | — |
| `value?` | `string` | — | — |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarCheckboxItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `checked?` | `CheckedState` | — | — |
| `disabled?` | `boolean` | — | — |
| `onCheckedChange?` | `(checked: boolean) => void` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| `textValue?` | `string` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `loop?` | `boolean` | — | Whether keyboard navigation should loop around |
| `onCloseAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on close. Can be prevented. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | — |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | — |
| `onInteractOutside?` | `(event: FocusOutsideEvent \| PointerDownOutsideEvent) => void` | — | — |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | — |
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

#### MenubarGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `variant?` | `"default" \| "destructive"` | `"default"` | `destructive` colours the item for dangerous actions (e.g. Delete). |
| `disabled?` | `boolean` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| `textValue?` | `string` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarLabel

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the label to line up with items that have a leading icon. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarMenu

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `value?` | `string` | — | — |

#### MenubarRadioGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `onValueChange?` | `(value: string) => void` | — | — |
| `value?` | `string` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarRadioItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `disabled?` | `boolean` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| `textValue?` | `string` | — | — |
| `value` | `string` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarShortcut

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarSub

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### MenubarSubContent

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

#### MenubarSubTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `disabled?` | `boolean` | — | — |
| `textValue?` | `string` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MenubarTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
