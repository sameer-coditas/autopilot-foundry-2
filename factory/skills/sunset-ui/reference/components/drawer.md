---
name: components/drawer.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/drawer.md.

# Drawer

A panel that slides up from the bottom and can be dragged closed.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Drawer, DrawerClose, DrawerContent, DrawerDescription, DrawerFooter, DrawerHeader, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `Drawer` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `dialog` with `aria-modal`, named by its title and described by its description.
- **Keyboard:** Focus moves inside on open and stays there (Tab and Shift+Tab cycle); Escape closes; focus returns to the trigger.
- **Notes:** Always give it a title (visually hidden if it must be); the rest of the page is hidden from screen readers while it is open.

## Default

Suits mobile: it can be dragged closed. On phones, both a Dialog and a side Sheet open as a bottom Drawer instead. Never open a drawer on a drawer: see [Dialog or drawer](/docs/dialog-or-drawer).

```tsx
import { Button, Drawer, DrawerClose, DrawerContent, DrawerDescription, DrawerFooter, DrawerHeader, DrawerTitle, DrawerTrigger } from "@coditas-ai/sunset-ui"

export default function DrawerDefault() {
  return (
    <Drawer>
      <DrawerTrigger>
        <Button variant="secondary">Open drawer</Button>
      </DrawerTrigger>
      <DrawerContent>
        <DrawerHeader>
          <DrawerTitle>Move goal</DrawerTitle>
          <DrawerDescription>Drag down, or press Escape, to close.</DrawerDescription>
        </DrawerHeader>
        <DrawerFooter>
          <Button>Submit</Button>
          <DrawerClose>
            <Button variant="secondary">Cancel</Button>
          </DrawerClose>
        </DrawerFooter>
      </DrawerContent>
    </Drawer>
  )
}
```

#### Drawer

| Prop | Type | Default | Description |
|---|---|---|---|
| `activeSnapPoint?` | `string \| number` | — | — |
| `autoFocus?` | `boolean` | — | — |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `closeThreshold?` | `number` | — | Number between 0 and 1 that determines when the drawer should be closed. Example: threshold of 0.5 would close the drawer if the user swiped for 50% of the height of the drawer or more. |
| `container?` | `HTMLElement` | — | — |
| `defaultOpen?` | `boolean` | — | Opened by default, skips initial enter animation. Still reacts to `open` state changes |
| `direction?` | `"bottom" \| "left" \| "right" \| "top"` | — | Direction of the drawer. Can be `top` or `bottom`, `left`, `right`. |
| `disablePreventScroll?` | `boolean` | — | When set to `true` prevents scrolling on the document body on mount, and restores it on unmount. |
| `dismissible?` | `boolean` | — | When `false` dragging, clicking outside, pressing esc, etc. will not close the drawer. Use this in comination with the `open` prop, otherwise you won't be able to open/close the drawer. |
| `fadeFromIndex?` | `number` | — | Index of a `snapPoint` from which the overlay fade should be applied. Defaults to the last snap point. |
| `fixed?` | `boolean` | — | When `true`, don't move the drawer upwards if there's space, but rather only change it's height so it's fully scrollable when the keyboard is open |
| `handleOnly?` | `boolean` | — | When `true` only allows the drawer to be dragged by the `<Drawer.Handle />` component. |
| `modal?` | `boolean` | — | When `false` it allows to interact with elements outside of the drawer without closing it. |
| `nested?` | `boolean` | — | — |
| `noBodyStyles?` | `boolean` | — | When `true` the `body` doesn't get any styles assigned from Vaul |
| `onAnimationEnd?` | `(open: boolean) => void` | — | Gets triggered after the open or close animation ends, it receives an `open` argument with the `open` state of the drawer by the time the function was triggered. Useful to revert any state changes for example. |
| `onClose?` | `() => void` | — | — |
| `onDrag?` | `(event: PointerEvent<HTMLDivElement>, percentageDragged: number) => void` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `onRelease?` | `(event: PointerEvent<HTMLDivElement>, open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |
| `preventScrollRestoration?` | `boolean` | — | — |
| `repositionInputs?` | `boolean` | — | When `true` Vaul will reposition inputs rather than scroll then into view if the keyboard is in the way. Setting it to `false` will fall back to the default browser behavior. |
| `scrollLockTimeout?` | `number` | — | Duration for which the drawer is not draggable after scrolling content inside of the drawer. |
| `setActiveSnapPoint?` | `(snapPoint: string \| number \| null) => void` | — | — |
| `setBackgroundColorOnScale?` | `boolean` | — | When `false` we don't change body's background color when the drawer is open. |
| `shouldScaleBackground?` | `boolean` | — | — |
| `snapPoints?` | `(string \| number)[]` | — | Array of numbers from 0 to 100 that corresponds to % of the screen a given snap point should take up. Should go from least visible. Example `[0.2, 0.5, 0.8]`. You can also use px values, which doesn't take screen height into account. |
| `snapToSequentialPoint?` | `boolean` | — | Disabled velocity based swiping for snap points. This means that a snap point won't be skipped even if the velocity is high enough. Useful if each snap point in a drawer is equally important. |

#### DrawerClose

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DrawerContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"default" \| "full" \| "lg" \| "sm" \| "xl"` | `"default"` | Width when the drawer opens from the left/right (top/bottom ignore this — they're drag-sized). |
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `onCloseAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on close. Can be prevented. |
| `onOpenAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on open. Can be prevented. |
| `deferPointerDownOutside?` | `boolean` | — | When `true`, a `'pointerdown'` event outside of the layered element will wait for the interaction's click event before dispatching, allowing third-party code to stop propagation of later events and cancel dismissal. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | Event handler called when the escape key is down. Can be prevented. |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | Event handler called when the focus moves outside of the `DismissableLayer`. Can be prevented. |
| `onInteractOutside?` | `(event: FocusOutsideEvent \| PointerDownOutsideEvent) => void` | — | Event handler called when an interaction happens outside the `DismissableLayer`. Specifically, when a `pointerdown` event happens outside or focus moves outside of it. Can be prevented. |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | Event handler called when the a `pointerdown` event happens outside of the `DismissableLayer`. Can be prevented. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DrawerDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DrawerFooter

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DrawerHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DrawerTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DrawerTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Size

With `direction="left"` or `"right"`, `size` sets its width. Top and bottom drawers size to their content.

```tsx
import { Button, Drawer, DrawerContent, DrawerDescription, DrawerHeader, DrawerTitle, DrawerTrigger, Stack } from "@coditas-ai/sunset-ui"

export default function DrawerSize() {
  return (
    <Stack direction="row" justify="center" wrap gap={2}>
      {(["sm", "default", "lg", "xl", "full"] as const).map((size) => (
        <Drawer key={size} direction="right">
          <DrawerTrigger>
            <Button variant="secondary">{size}</Button>
          </DrawerTrigger>
          <DrawerContent size={size}>
            <DrawerHeader>
              <DrawerTitle>size=&quot;{size}&quot;</DrawerTitle>
              <DrawerDescription>`size` sets the width of a left or right drawer. Top and bottom drawers size to their content.</DrawerDescription>
            </DrawerHeader>
          </DrawerContent>
        </Drawer>
      ))}
    </Stack>
  )
}
```
