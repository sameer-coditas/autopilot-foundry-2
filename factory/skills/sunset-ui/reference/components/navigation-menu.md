---
name: components/navigation-menu.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/navigation-menu.md.

# NavigationMenu

Top-level site navigation with dropdown panels.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { NavigationMenu, NavigationMenuContent, NavigationMenuIndicator, NavigationMenuItem, NavigationMenuLink, NavigationMenuList, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `nav` with a list of links and disclosure buttons (`aria-expanded`).
- **Keyboard:** Tab moves through the triggers; Enter or Space opens a panel; Escape closes it.

## Default

Links, and triggers that open a panel of links. The current page's link (`active`) has the accent fill and a heavier weight. Below 48rem the list stays on one line and scrolls sideways.

```tsx
import {
  NavigationMenu,
  NavigationMenuContent,
  NavigationMenuItem,
  NavigationMenuLink,
  NavigationMenuList,
  NavigationMenuTrigger,
} from "@coditas-ai/sunset-ui"

export default function NavigationMenuDefault() {
  return (
    <NavigationMenu>
      <NavigationMenuList>
        <NavigationMenuItem>
          <NavigationMenuTrigger>Products</NavigationMenuTrigger>
          <NavigationMenuContent>
            <ul style={{ display: "grid", gap: "var(--sunset-space-1)", width: "15rem", margin: 0, padding: "var(--sunset-space-2)", listStyle: "none" }}>
              <li><NavigationMenuLink href="#analytics">Analytics</NavigationMenuLink></li>
              <li><NavigationMenuLink href="#billing">Billing</NavigationMenuLink></li>
            </ul>
          </NavigationMenuContent>
        </NavigationMenuItem>
        <NavigationMenuItem>
          <NavigationMenuLink href="#docs">Docs</NavigationMenuLink>
        </NavigationMenuItem>
      </NavigationMenuList>
    </NavigationMenu>
  )
}
```

#### NavigationMenu

| Prop | Type | Default | Description |
|---|---|---|---|
| `viewport?` | `boolean` | `true` | `true` renders every item's content in one shared panel below the menu, which animates its size as you move between items. `false` gives each item its own dropdown directly under its trigger. |
| `defaultValue?` | `string` | — | — |
| `delayDuration?` | `number` | — | The duration from when the pointer enters the trigger until the tooltip gets opened. |
| `dir?` | `Direction` | — | — |
| `onValueChange?` | `(value: string) => void` | — | — |
| `orientation?` | `Orientation` | — | — |
| `skipDelayDuration?` | `number` | — | How much time a user has to enter another trigger without incurring a delay again. |
| `value?` | `string` | — | — |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### NavigationMenuContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `deferPointerDownOutside?` | `boolean` | — | When `true`, a `'pointerdown'` event outside of the layered element will wait for the interaction's click event before dispatching, allowing third-party code to stop propagation of later events and cancel dismissal. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | Event handler called when the escape key is down. Can be prevented. |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | Event handler called when the focus moves outside of the `DismissableLayer`. Can be prevented. |
| `onInteractOutside?` | `(event: FocusOutsideEvent \| PointerDownOutsideEvent) => void` | — | Event handler called when an interaction happens outside the `DismissableLayer`. Specifically, when a `pointerdown` event happens outside or focus moves outside of it. Can be prevented. |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | Event handler called when the a `pointerdown` event happens outside of the `DismissableLayer`. Can be prevented. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### NavigationMenuIndicator

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### NavigationMenuItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `value?` | `string` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### NavigationMenuLink

| Prop | Type | Default | Description |
|---|---|---|---|
| `active?` | `boolean` | — | — |
| `onSelect?` | `(event: Event) => void` | — | — |
| … | | | Plus 285 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### NavigationMenuList

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### NavigationMenuTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### NavigationMenuViewport

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
