---
name: components/dialog.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/dialog.md.

# Dialog

A window over the page for a focused task.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Dialog, DialogClose, DialogContent, DialogDescription, DialogFooter, DialogHeader, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `DialogContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `dialog` with `aria-modal`, named by its title and described by its description.
- **Keyboard:** Focus moves inside on open and stays there (Tab and Shift+Tab cycle); Escape closes; focus returns to the trigger.
- **Notes:** Always give it a title (visually hidden if it must be); the rest of the page is hidden from screen readers while it is open.

## Default

Opens from its trigger; focus stays inside until it closes. The × sits in the title row. Use a Dialog to confirm, delete or discard; for a create or edit form in one step, of any length (`size` for a wide one); for a decision that must block the page; or to preview one item with no list around it. A row's detail beside its list, filters and settings go in a drawer (Sheet): see [Dialog or drawer](/docs/dialog-or-drawer). Never open a dialog on a dialog.

```tsx
import { Button, Dialog, DialogClose, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle, DialogTrigger, Input, Label, Stack } from "@coditas-ai/sunset-ui"

export default function DialogDefault() {
  return (
    <Dialog>
      <DialogTrigger>
        <Button variant="secondary">Edit profile</Button>
      </DialogTrigger>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>Edit profile</DialogTitle>
          <DialogDescription>Changes are saved when you press Save.</DialogDescription>
        </DialogHeader>
        <Stack gap={2}>
          <Label htmlFor="dlg-name">Name</Label>
          <Input id="dlg-name" defaultValue="Ada Lovelace" />
        </Stack>
        <DialogFooter>
          <DialogClose>
            <Button variant="secondary">Cancel</Button>
          </DialogClose>
          <Button>Save</Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  )
}
```

#### Dialog

| Prop | Type | Default | Description |
|---|---|---|---|
| `confirmDiscard?` | `boolean` | `false` | Ask "Discard changes?" before the dialog closes (× button, Escape, a click outside, or a `DialogClose`) after the user has changed anything inside it: typed in a field, or picked in a Select, Combobox, Checkbox, Switch, RadioGroup, Slider, DatePicker or Dropzone. Closing with `setOpen(false)` on a controlled `open` (for example after saving) skips the check, and every reopen starts clean. |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `modal?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### DialogClose

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DialogContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `closeDisabled?` | `boolean` | `false` | The dialog can't be closed for now: the × is disabled, and Escape and a click outside do nothing. Set it while a form inside is submitting, so it isn't closed halfway (PMS2-G100). |
| `height?` | `string \| number` | — | A fixed height (number = px, or any CSS length), so the dialog doesn't grow or shrink with its content; it never exceeds the screen less 16px a side, and scrolls inside. Default: as tall as its content. |
| `showCloseButton?` | `boolean` | `true` | Show an × button in the top-right corner that closes the dialog. |
| `size?` | `"default" \| "full" \| "lg" \| "md" \| "xl"` | `"default"` | Width from 640px screens up: `default` 384px, `md` 512px (a two-column form), `lg` 768px (a wide form or two months of calendar), `xl` 1024px (a two-pane picker, a sectioned editor), `full` the screen less 16px a side, and as tall too. Below 640px every size fills the screen less 16px a side. |
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `onCloseAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on close. Can be prevented. |
| `onOpenAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on open. Can be prevented. |
| `deferPointerDownOutside?` | `boolean` | — | When `true`, a `'pointerdown'` event outside of the layered element will wait for the interaction's click event before dispatching, allowing third-party code to stop propagation of later events and cancel dismissal. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | Event handler called when the escape key is down. Can be prevented. |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | Event handler called when the focus moves outside of the `DismissableLayer`. Can be prevented. |
| `onInteractOutside?` | `(event: FocusOutsideEvent \| PointerDownOutsideEvent) => void` | — | Event handler called when an interaction happens outside the `DismissableLayer`. Specifically, when a `pointerdown` event happens outside or focus moves outside of it. Can be prevented. |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | Event handler called when the a `pointerdown` event happens outside of the `DismissableLayer`. Can be prevented. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DialogDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DialogFooter

| Prop | Type | Default | Description |
|---|---|---|---|
| `showCloseButton?` | `boolean` | `false` | Add an outline "Close" button after the footer's other content that closes the dialog. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DialogHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DialogTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DialogTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Confirm discard

`confirmDiscard` on Dialog (or Sheet) asks "Discard changes?" (an AlertDialog) when the user closes it after changing anything inside: typing in a field, or a pick in a Select, Combobox, Checkbox, Switch, RadioGroup, Slider, DatePicker or Dropzone. Closing with `setOpen(false)` on a controlled `open`, for example after saving, skips the check, and every reopen starts clean.

```tsx
import { Button, Dialog, DialogClose, DialogContent, DialogFooter, DialogHeader, DialogTitle, DialogTrigger, Input, Label, Stack } from "@coditas-ai/sunset-ui"

export default function DialogDiscard() {
  return (
    <Dialog confirmDiscard>
      <DialogTrigger>
        <Button variant="secondary">Edit name</Button>
      </DialogTrigger>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>Edit name</DialogTitle>
        </DialogHeader>
        <Stack gap={2}>
          <Label htmlFor="dlg-discard-name">Name</Label>
          <Input id="dlg-discard-name" defaultValue="Ada Lovelace" />
        </Stack>
        <DialogFooter>
          <DialogClose>
            <Button variant="secondary">Cancel</Button>
          </DialogClose>
          <Button>Save</Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  )
}
```

## Sizes

`size` on DialogContent sets its width from 640px screens up: `default` 384px, `md` 512px for a two-column form, `lg` 768px for a wide form or two months of calendar, `xl` 1024px for a two-pane picker or a sectioned editor, `full` the whole screen less 16px a side. `height` fixes its height (the footer stays at the bottom). A dialog is never taller than the screen: a tall one scrolls inside, and its header and footer stay in view.

```tsx
import { Button, Dialog, DialogClose, DialogContent, DialogFooter, DialogHeader, DialogTitle, DialogTrigger, Input, Label, Stack } from "@coditas-ai/sunset-ui"

export default function DialogSizes() {
  return (
    <Dialog>
      <DialogTrigger>
        <Button variant="secondary">Add project</Button>
      </DialogTrigger>
      <DialogContent size="md">
        <DialogHeader>
          <DialogTitle>Add project</DialogTitle>
        </DialogHeader>
        <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "var(--sunset-space-4)" }}>
          <Stack gap={2}>
            <Label htmlFor="dlg-size-name">Name</Label>
            <Input id="dlg-size-name" defaultValue="Atlas" />
          </Stack>
          <Stack gap={2}>
            <Label htmlFor="dlg-size-code">Code</Label>
            <Input id="dlg-size-code" defaultValue="ATL" />
          </Stack>
        </div>
        <DialogFooter>
          <DialogClose>
            <Button variant="secondary">Cancel</Button>
          </DialogClose>
          <Button>Add</Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  )
}
```

## While it submits

`closeDisabled` on DialogContent keeps the dialog open while a form inside is sending: the × is disabled, and Escape and a click outside do nothing. Set it with the submit button's `loading`.

```tsx
"use client"

import * as React from "react"
import { Button, Dialog, DialogContent, DialogDescription, DialogFooter, DialogHeader, DialogTitle, DialogTrigger, Textarea } from "@coditas-ai/sunset-ui"

export default function DialogBusy() {
  const [open, setOpen] = React.useState(false)
  const [sending, setSending] = React.useState(false)
  return (
    <Dialog open={open} onOpenChange={setOpen}>
      <DialogTrigger>
        <Button variant="secondary">Contact support</Button>
      </DialogTrigger>
      <DialogContent closeDisabled={sending}>
        <DialogHeader>
          <DialogTitle>Contact support</DialogTitle>
          <DialogDescription>While it sends, the dialog can't be closed.</DialogDescription>
        </DialogHeader>
        <Textarea aria-label="Message" defaultValue="The export stops at 80%." />
        <DialogFooter>
          <Button
            loading={sending}
            onClick={() => {
              setSending(true)
              setTimeout(() => {
                setSending(false)
                setOpen(false)
              }, 1500)
            }}
          >
            Send
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  )
}
```
