---
name: components/sheet.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/sheet.md.

# Sheet

A panel that slides in from an edge of the screen.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Sheet, SheetBody, SheetClose, SheetContent, SheetDescription, SheetFooter, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `SheetContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `dialog` with `aria-modal`, named by its title and described by its description.
- **Keyboard:** Focus moves inside on open and stays there (Tab and Shift+Tab cycle); Escape closes; focus returns to the trigger.
- **Notes:** Always give it a title (visually hidden if it must be); the rest of the page is hidden from screen readers while it is open.

## Default

`side` picks the edge it slides in from. Use a side Sheet (a drawer) for the detail of a list row while the list stays in view; a long or multi-section form; filters and settings; or a side task while the user reads the page. Otherwise use a Dialog: see [Dialog or drawer](/docs/dialog-or-drawer). Never open a drawer on a drawer; a dialog on a drawer ("Discard changes?") is allowed.

```tsx
import { Button, Sheet, SheetClose, SheetContent, SheetDescription, SheetFooter, SheetHeader, SheetTitle, SheetTrigger, Stack } from "@coditas-ai/sunset-ui"

export default function SheetDefault() {
  return (
    <Stack direction="row" gap={2}>
      {(["left", "right", "top", "bottom"] as const).map((side) => (
        <Sheet key={side}>
          <SheetTrigger>
            <Button variant="secondary">{side}</Button>
          </SheetTrigger>
          <SheetContent side={side}>
            <SheetHeader>
              <SheetTitle>From the {side}</SheetTitle>
              <SheetDescription>A sheet slides in from any edge.</SheetDescription>
            </SheetHeader>
            <SheetFooter>
              <SheetClose>
                <Button variant="secondary">Close</Button>
              </SheetClose>
            </SheetFooter>
          </SheetContent>
        </Sheet>
      ))}
    </Stack>
  )
}
```

#### Sheet

| Prop | Type | Default | Description |
|---|---|---|---|
| `confirmDiscard?` | `boolean` | `false` | Ask "Discard changes?" before the sheet closes after the user has changed anything inside it, as Dialog's `confirmDiscard` does (VENDR-G044). |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `modal?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### SheetBody

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SheetClose

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SheetContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `showCloseButton?` | `boolean` | `true` | Show an × button in the top-right corner that closes the sheet. |
| `side?` | `"bottom" \| "left" \| "right" \| "top"` | `"right"` | Which edge the sheet slides in from. `left`/`right` sheets are full height; `top`/`bottom` are full width. |
| `size?` | `"2xl" \| "3xl" \| "default" \| "full" \| "lg" \| "sm" \| "xl"` | `"default"` | Max width of a left/right sheet (top/bottom are always full-width): sm 360px, default 384px, lg 512px, xl 576px, 2xl 768px, 3xl 960px, or full. |
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `onCloseAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on close. Can be prevented. |
| `onOpenAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on open. Can be prevented. |
| `deferPointerDownOutside?` | `boolean` | — | When `true`, a `'pointerdown'` event outside of the layered element will wait for the interaction's click event before dispatching, allowing third-party code to stop propagation of later events and cancel dismissal. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | Event handler called when the escape key is down. Can be prevented. |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | Event handler called when the focus moves outside of the `DismissableLayer`. Can be prevented. |
| `onInteractOutside?` | `(event: FocusOutsideEvent \| PointerDownOutsideEvent) => void` | — | Event handler called when an interaction happens outside the `DismissableLayer`. Specifically, when a `pointerdown` event happens outside or focus moves outside of it. Can be prevented. |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | Event handler called when the a `pointerdown` event happens outside of the `DismissableLayer`. Can be prevented. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SheetDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SheetFooter

| Prop | Type | Default | Description |
|---|---|---|---|
| `layout?` | `"column" \| "row"` | `"column"` | `column` stacks the buttons full width; `row` puts them side by side at the end (Cancel, then Save). |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SheetHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SheetTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SheetTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Size

`size` sets the width of a left or right sheet: `sm` (360px), `default` (384px), `lg` (512px), `xl` (576px), `2xl` (768px), `3xl` (960px) or `full`.

```tsx
import { Button, Sheet, SheetContent, SheetDescription, SheetHeader, SheetTitle, SheetTrigger, Stack } from "@coditas-ai/sunset-ui"

export default function SheetSize() {
  return (
    <Stack direction="row" justify="center" wrap gap={2}>
      {(["sm", "default", "lg", "xl", "2xl", "3xl", "full"] as const).map((size) => (
        <Sheet key={size}>
          <SheetTrigger>
            <Button variant="secondary">{size}</Button>
          </SheetTrigger>
          <SheetContent side="right" size={size}>
            <SheetHeader>
              <SheetTitle>size=&quot;{size}&quot;</SheetTitle>
              <SheetDescription>The width of a left or right sheet.</SheetDescription>
            </SheetHeader>
          </SheetContent>
        </Sheet>
      ))}
    </Stack>
  )
}
```

## Footer buttons in a row

`layout="row"` on SheetFooter puts its buttons side by side at the end (Cancel, then the action) instead of stacked full width.

```tsx
import { Button, Sheet, SheetBody, SheetClose, SheetContent, SheetFooter, SheetHeader, SheetTitle, SheetTrigger } from "@coditas-ai/sunset-ui"

export default function SheetFooterRow() {
  return (
    <Sheet>
      <SheetTrigger>
        <Button variant="secondary">Filters</Button>
      </SheetTrigger>
      <SheetContent size="sm">
        <SheetHeader>
          <SheetTitle>Filters</SheetTitle>
        </SheetHeader>
        <SheetBody>Status, owner and dates.</SheetBody>
        <SheetFooter layout="row">
          <SheetClose>
            <Button variant="secondary">Cancel</Button>
          </SheetClose>
          <Button>Apply</Button>
        </SheetFooter>
      </SheetContent>
    </Sheet>
  )
}
```

## Scrolling body

SheetBody takes the space between the header and footer and scrolls when its content is long.

```tsx
import { Button, Sheet, SheetBody, SheetClose, SheetContent, SheetDescription, SheetFooter, SheetHeader, SheetTitle, SheetTrigger } from "@coditas-ai/sunset-ui"

export default function SheetBodyPreview() {
  return (
    <Sheet>
      <SheetTrigger>
        <Button variant="secondary">Open</Button>
      </SheetTrigger>
      <SheetContent size="2xl">
        <SheetHeader>
          <SheetTitle>Long content</SheetTitle>
          <SheetDescription>Header and footer stay put; the body scrolls.</SheetDescription>
        </SheetHeader>
        <SheetBody>
          {Array.from({ length: 30 }, (_, i) => (
            <p key={i} style={{ margin: "0 0 var(--sunset-space-3)" }}>Paragraph {i + 1}</p>
          ))}
        </SheetBody>
        <SheetFooter>
          <SheetClose>
            <Button variant="secondary">Close</Button>
          </SheetClose>
        </SheetFooter>
      </SheetContent>
    </Sheet>
  )
}
```
