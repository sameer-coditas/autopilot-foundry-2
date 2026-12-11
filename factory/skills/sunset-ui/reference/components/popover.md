---
name: components/popover.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/popover.md.

# Popover

Rich content in a floating panel next to its trigger.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Popover, PopoverAnchor, PopoverContent, PopoverDescription, PopoverHeader, PopoverTitle, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `PopoverContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `dialog` (non-modal), tied to its trigger with `aria-expanded` and `aria-controls`.
- **Keyboard:** Enter or Space on the trigger opens; Tab moves inside; Escape closes and returns focus.

## Default

Opens on click and closes on an outside click or Escape.

```tsx
import { Button, Input, Label, Popover, PopoverContent, PopoverDescription, PopoverHeader, PopoverTitle, PopoverTrigger } from "@coditas-ai/sunset-ui"

export default function PopoverDefault() {
  return (
    <Popover>
      <PopoverTrigger>
        <Button variant="secondary">Dimensions</Button>
      </PopoverTrigger>
      <PopoverContent>
        <PopoverHeader>
          <PopoverTitle>Dimensions</PopoverTitle>
          <PopoverDescription>Set the layer&apos;s size.</PopoverDescription>
        </PopoverHeader>
        <div style={{ display: "grid", gridTemplateColumns: "5rem 1fr", alignItems: "center", gap: "var(--sunset-space-2)" }}>
          <Label htmlFor="pw">Width</Label>
          <Input id="pw" defaultValue="100%" />
        </div>
      </PopoverContent>
    </Popover>
  )
}
```

#### Popover

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `modal?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### PopoverAnchor

| Prop | Type | Default | Description |
|---|---|---|---|
| `virtualRef?` | `RefObject<Measurable \| null>` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PopoverContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `flush?` | `boolean` | `false` | No inner padding or gap, so a header, a scrolling list and a footer sit edge to edge (a notification panel), and no taller than the room between the trigger and the screen's edge: give the list `min-height: 0` and `overflow-y: auto` (or a ScrollArea) so it scrolls. |
| `size?` | `"default" \| "lg" \| "md"` | `"default"` | Width: `default` 288px, `md` 360px, `lg` 420px (a notification panel); never wider than the screen less 16px a side. |
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `onCloseAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on close. Can be prevented. |
| `onOpenAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on open. Can be prevented. |
| `deferPointerDownOutside?` | `boolean` | — | When `true`, a `'pointerdown'` event outside of the layered element will wait for the interaction's click event before dispatching, allowing third-party code to stop propagation of later events and cancel dismissal. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | Event handler called when the escape key is down. Can be prevented. |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | Event handler called when the focus moves outside of the `DismissableLayer`. Can be prevented. |
| `onInteractOutside?` | `(event: FocusOutsideEvent \| PointerDownOutsideEvent) => void` | — | Event handler called when an interaction happens outside the `DismissableLayer`. Specifically, when a `pointerdown` event happens outside or focus moves outside of it. Can be prevented. |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | Event handler called when the a `pointerdown` event happens outside of the `DismissableLayer`. Can be prevented. |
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

#### PopoverDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PopoverHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PopoverTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PopoverTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Size

`size` on PopoverContent: `default` 288px, `md` 360px, `lg` 420px (a notification panel). It is never wider than the screen less 16px a side.

```tsx
import { Button, Popover, PopoverContent, PopoverDescription, PopoverHeader, PopoverTitle, PopoverTrigger } from "@coditas-ai/sunset-ui"

export default function PopoverSize() {
  return (
    <Popover>
      <PopoverTrigger>
        <Button variant="secondary">Notifications</Button>
      </PopoverTrigger>
      <PopoverContent size="lg" align="end">
        <PopoverHeader>
          <PopoverTitle>Notifications</PopoverTitle>
          <PopoverDescription>Three new since yesterday: an approval, a comment and a mention.</PopoverDescription>
        </PopoverHeader>
      </PopoverContent>
    </Popover>
  )
}
```

## Flush

`flush` on PopoverContent drops the inner padding and gap, so a header, a scrolling list and a footer sit edge to edge, and caps its height to the room between the trigger and the screen's edge. Give the list `min-height: 0` and `overflow-y: auto` so it scrolls inside.

```tsx
import { Button, Popover, PopoverContent, PopoverTitle, PopoverTrigger } from "@coditas-ai/sunset-ui"

const NOTIFICATIONS = [
  "Asha approved your leave request",
  "Dev commented on the Q4 plan",
  "Meera mentioned you in Hiring sync",
  "Your expense report was paid",
  "Ravi added you to Project Atlas",
  "The design review moved to 3 pm",
  "Priya shared the onboarding checklist",
  "Two new candidates applied for Frontend",
]

export default function PopoverFlush() {
  return (
    <Popover>
      <PopoverTrigger>
        <Button variant="secondary">Notifications</Button>
      </PopoverTrigger>
      <PopoverContent flush size="lg" align="end">
        <div style={{ padding: "var(--sunset-space-3) var(--sunset-space-4)", borderBottom: "1px solid var(--sunset-border)" }}>
          <PopoverTitle>Notifications</PopoverTitle>
        </div>
        <div style={{ flex: 1, minHeight: 0, overflowY: "auto" }}>
          {NOTIFICATIONS.map((text) => (
            <div key={text} style={{ padding: "var(--sunset-space-3) var(--sunset-space-4)", borderBottom: "1px solid var(--sunset-border)" }}>
              {text}
            </div>
          ))}
        </div>
        <div style={{ display: "flex", justifyContent: "flex-end", padding: "var(--sunset-space-2) var(--sunset-space-3)" }}>
          <Button variant="ghost" size="small">Mark all as read</Button>
        </div>
      </PopoverContent>
    </Popover>
  )
}
```
