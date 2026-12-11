---
name: components/dropdown-menu.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/dropdown-menu.md.

# DropdownMenu

A menu of actions that opens from a button.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { DropdownMenu, DropdownMenuCheckboxItem, DropdownMenuContent, DropdownMenuGroup, DropdownMenuItem, DropdownMenuLabel, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `DropdownMenuContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `menu` with `menuitem`, `menuitemcheckbox` and `menuitemradio`; submenus open from a `menuitem` with `aria-haspopup`.
- **Keyboard:** ArrowDown/ArrowUp move (wrapping); Home/End jump; Enter or Space activates; ArrowRight opens a submenu and ArrowLeft closes it; typing a letter jumps to an item; Escape closes and returns focus to the trigger.

## Default

Items, checkbox and radio items, groups, submenus and shortcuts.

```tsx
import {
  Button,
  DropdownMenu,
  DropdownMenuCheckboxItem,
  DropdownMenuContent,
  DropdownMenuGroup,
  DropdownMenuItem,
  DropdownMenuLabel,
  DropdownMenuRadioGroup,
  DropdownMenuRadioItem,
  DropdownMenuSeparator,
  DropdownMenuShortcut,
  DropdownMenuSub,
  DropdownMenuSubContent,
  DropdownMenuSubTrigger,
  DropdownMenuTrigger,
} from "@coditas-ai/sunset-ui"

export default function DropdownMenuDefault() {
  return (
    <DropdownMenu>
      <DropdownMenuTrigger>
        <Button variant="secondary">Open menu</Button>
      </DropdownMenuTrigger>
      <DropdownMenuContent>
        <DropdownMenuLabel>My account</DropdownMenuLabel>
        <DropdownMenuGroup>
          <DropdownMenuItem>
            Profile <DropdownMenuShortcut>⇧⌘P</DropdownMenuShortcut>
          </DropdownMenuItem>
          <DropdownMenuItem>Settings</DropdownMenuItem>
        </DropdownMenuGroup>
        <DropdownMenuSeparator />
        <DropdownMenuCheckboxItem checked>Show status bar</DropdownMenuCheckboxItem>
        <DropdownMenuRadioGroup value="top">
          <DropdownMenuRadioItem value="top">Panel at top</DropdownMenuRadioItem>
          <DropdownMenuRadioItem value="bottom">Panel at bottom</DropdownMenuRadioItem>
        </DropdownMenuRadioGroup>
        <DropdownMenuSeparator />
        <DropdownMenuSub>
          <DropdownMenuSubTrigger>Invite users</DropdownMenuSubTrigger>
          <DropdownMenuSubContent>
            <DropdownMenuItem>Email</DropdownMenuItem>
            <DropdownMenuItem>Message</DropdownMenuItem>
          </DropdownMenuSubContent>
        </DropdownMenuSub>
        <DropdownMenuItem variant="destructive">Log out</DropdownMenuItem>
      </DropdownMenuContent>
    </DropdownMenu>
  )
}
```

#### DropdownMenu

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `dir?` | `Direction` | — | — |
| `modal?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### DropdownMenuCheckboxItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `keepOpen?` | `boolean` | `false` | The menu stays open after the item is ticked, to tick several in a row. |
| `checked?` | `CheckedState` | — | — |
| `disabled?` | `boolean` | — | — |
| `onCheckedChange?` | `(checked: boolean) => void` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| `textValue?` | `string` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `maxHeight?` | `string \| number` | — | The tallest the menu gets (number = px, or any CSS length); a longer list scrolls inside. Default: the room on screen. |
| `width?` | `"auto" \| "default" \| "lg" \| "sm" \| "trigger"` | — | Content width: matches the trigger by default, or a fixed sm/default/lg, or auto (content-sized). |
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

#### DropdownMenuGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `variant?` | `"default" \| "destructive"` | `"default"` | `destructive` colours the item for dangerous actions (e.g. Delete). |
| `disabled?` | `boolean` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| `textValue?` | `string` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuLabel

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the label to line up with items that have a leading icon. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuRadioGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `onValueChange?` | `(value: string) => void` | — | — |
| `value?` | `string` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuRadioItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `disabled?` | `boolean` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| `textValue?` | `string` | — | — |
| `value` | `string` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuSearch

A search field at the top of a menu, to filter a long list (such as checkbox items). It keeps the letters you type (the menu's jump-to-item typing is off while it has focus); ArrowDown moves into the list. Filter the items yourself from `value`.

| Prop | Type | Default | Description |
|---|---|---|---|
| `onValueChange` | `(value: string) => void` | — | Called with the new text as it is typed. |
| `placeholder?` | `string` | `"Search"` | — |
| `value` | `string` | — | The search text. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuShortcut

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuSub

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### DropdownMenuSubContent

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

#### DropdownMenuSubTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `inset?` | `boolean` | — | Indent the item to line up with items that have a leading icon. |
| `disabled?` | `boolean` | — | — |
| `textValue?` | `string` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropdownMenuTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Width

`width` on DropdownMenuContent: `auto` fits the items, `trigger` matches the trigger (neither goes under 128px), and `sm`, `default` and `lg` are fixed widths.

```tsx
import { Button, DropdownMenu, DropdownMenuContent, DropdownMenuItem, DropdownMenuTrigger, Stack } from "@coditas-ai/sunset-ui"

export default function DropdownMenuWidth() {
  return (
    <Stack direction="row" justify="center" wrap gap={2}>
      {(["auto", "trigger", "sm", "default", "lg"] as const).map((width) => (
        <DropdownMenu key={width}>
          <DropdownMenuTrigger>
            <Button variant="secondary">width=&quot;{width}&quot;</Button>
          </DropdownMenuTrigger>
          <DropdownMenuContent width={width}>
            <DropdownMenuItem>An item</DropdownMenuItem>
            <DropdownMenuItem>A somewhat longer item</DropdownMenuItem>
          </DropdownMenuContent>
        </DropdownMenu>
      ))}
    </Stack>
  )
}
```

## Long lists and search

`maxHeight` on DropdownMenuContent caps the menu (a number in px or any CSS length); a longer list scrolls. DropdownMenuSearch is a search field at the top: it keeps the letters you type and ArrowDown moves into the list; filter the items yourself from its `value`. `keepOpen` on a DropdownMenuCheckboxItem keeps the menu open, to tick several.

```tsx
"use client"

import * as React from "react"
import { Button, DropdownMenu, DropdownMenuCheckboxItem, DropdownMenuContent, DropdownMenuSearch, DropdownMenuTrigger } from "@coditas-ai/sunset-ui"

const PEOPLE = ["Ada Lovelace", "Alan Turing", "Barbara Liskov", "Donald Knuth", "Edsger Dijkstra", "Grace Hopper", "Katherine Johnson", "Margaret Hamilton", "Tim Berners-Lee"]

export default function DropdownMenuSearchPreview() {
  const [query, setQuery] = React.useState("")
  const [picked, setPicked] = React.useState<string[]>(["Grace Hopper"])
  const shown = PEOPLE.filter((p) => p.toLowerCase().includes(query.toLowerCase()))
  return (
    <DropdownMenu>
      <DropdownMenuTrigger>
        <Button variant="secondary">Reviewers ({picked.length})</Button>
      </DropdownMenuTrigger>
      <DropdownMenuContent width="default" maxHeight={240}>
        <DropdownMenuSearch value={query} onValueChange={setQuery} placeholder="Search people" />
        {shown.map((p) => (
          <DropdownMenuCheckboxItem
            key={p}
            keepOpen
            checked={picked.includes(p)}
            onCheckedChange={(on) => setPicked(on ? [...picked, p] : picked.filter((x) => x !== p))}
          >
            {p}
          </DropdownMenuCheckboxItem>
        ))}
      </DropdownMenuContent>
    </DropdownMenu>
  )
}
```
