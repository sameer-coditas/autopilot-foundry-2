---
name: components/alert-dialog.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/alert-dialog.md.

# AlertDialog

A dialog that asks the user to confirm or cancel before continuing.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `AlertDialogContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `alertdialog` with `aria-modal`, named by its title and described by its description.
- **Keyboard:** Focus moves inside on open and stays there (Tab and Shift+Tab cycle); Escape closes; focus returns to the trigger.
- **Notes:** Focus starts on the least destructive action; it doesn't close on an outside click.

## Default

It doesn't close on an outside click: the user has to choose.

```tsx
import {
  AlertDialog,
  AlertDialogAction,
  AlertDialogCancel,
  AlertDialogContent,
  AlertDialogDescription,
  AlertDialogFooter,
  AlertDialogHeader,
  AlertDialogTitle,
  AlertDialogTrigger,
  Button,
} from "@coditas-ai/sunset-ui"

export default function AlertDialogDefault() {
  return (
    <AlertDialog>
      <AlertDialogTrigger>
        <Button variant="destructive">Delete project</Button>
      </AlertDialogTrigger>
      <AlertDialogContent>
        <AlertDialogHeader>
          <AlertDialogTitle>Delete this project?</AlertDialogTitle>
          <AlertDialogDescription>This can&apos;t be undone. Its files and history go with it.</AlertDialogDescription>
        </AlertDialogHeader>
        <AlertDialogFooter>
          <AlertDialogCancel>Cancel</AlertDialogCancel>
          <AlertDialogAction variant="destructive">Delete</AlertDialogAction>
        </AlertDialogFooter>
      </AlertDialogContent>
    </AlertDialog>
  )
}
```

#### AlertDialog

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |

#### AlertDialogAction

| Prop | Type | Default | Description |
|---|---|---|---|
| `closeOnClick?` | `boolean` | `true` | Close the dialog on click. Set false to keep it open while the action runs (show `loading`), and close it yourself through `open`/`onOpenChange` when it succeeds, or keep it open to show an error. |
| `loading?` | `boolean` | `false` | Shows a spinner in place of the label and ignores clicks, as Button's `loading` does: the confirmed action is running. |
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height, padding and text size: `xsmall` is 24px tall (with `square`, a 24px icon button), `small` 28px, `compact` 32px, `medium` 40px, `comfortable` 48px, `large` 56px (icons scale with it). |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"default"` | Visual style. `default` is the filled primary button; `secondary` is lower-emphasis (white, with an outline); `primary-outline` is a primary-blue outline with no fill; `ghost` has no background until hovered; `destructive` is tinted for dangerous actions and `outline-destructive` is a red outline with no fill; `link` looks like an underlined text link, `link-muted` the same in the muted text colour and `link-destructive` in red. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertDialogCancel

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"secondary"` | Visual style, as for Button's `variant`. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertDialogContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"default" \| "md" \| "sm"` | `"default"` | `default` is 320px wide, growing to 384px from the `sm` breakpoint, where its header turns left-aligned. `sm` stays 320px and centred, with the footer's buttons side by side in two equal columns. `md` is laid out like `default` but 512px wide from the `sm` breakpoint, for a long title or a description of several lines (LNDOV-G010). |
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `onCloseAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on close. Can be prevented. |
| `onOpenAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on open. Can be prevented. |
| `deferPointerDownOutside?` | `boolean` | — | When `true`, a `'pointerdown'` event outside of the layered element will wait for the interaction's click event before dispatching, allowing third-party code to stop propagation of later events and cancel dismissal. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | Event handler called when the escape key is down. Can be prevented. |
| `onFocusOutside?` | `(event: FocusOutsideEvent) => void` | — | Event handler called when the focus moves outside of the `DismissableLayer`. Can be prevented. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertDialogDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertDialogFooter

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertDialogHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertDialogMedia

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertDialogTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AlertDialogTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Confirm, then wait

For an action that takes a moment (a delete request), keep the dialog open: `closeOnClick={false}` on AlertDialogAction, `loading` while it runs, then close it yourself through `open`. If it fails, keep it open and say why. `loading` also stops a second click.

```tsx
"use client"

import * as React from "react"
import {
  AlertDialog,
  AlertDialogAction,
  AlertDialogCancel,
  AlertDialogContent,
  AlertDialogDescription,
  AlertDialogFooter,
  AlertDialogHeader,
  AlertDialogTitle,
  AlertDialogTrigger,
  Button,
} from "@coditas-ai/sunset-ui"

export default function AlertDialogLoading() {
  const [open, setOpen] = React.useState(false)
  const [deleting, setDeleting] = React.useState(false)
  const remove = () => {
    setDeleting(true)
    // Your request here. Close on success; on failure, keep the dialog open and say what went wrong.
    setTimeout(() => {
      setDeleting(false)
      setOpen(false)
    }, 1500)
  }
  return (
    <AlertDialog open={open} onOpenChange={setOpen}>
      <AlertDialogTrigger>
        <Button variant="destructive">Delete project</Button>
      </AlertDialogTrigger>
      <AlertDialogContent>
        <AlertDialogHeader>
          <AlertDialogTitle>Delete this project?</AlertDialogTitle>
          <AlertDialogDescription>This can&apos;t be undone. Its files and history go with it.</AlertDialogDescription>
        </AlertDialogHeader>
        <AlertDialogFooter>
          <AlertDialogCancel disabled={deleting}>Cancel</AlertDialogCancel>
          <AlertDialogAction variant="destructive" closeOnClick={false} loading={deleting} onClick={remove}>
            Delete
          </AlertDialogAction>
        </AlertDialogFooter>
      </AlertDialogContent>
    </AlertDialog>
  )
}
```

## Wider

`size="md"` on AlertDialogContent is 512px wide from 640px screens up, for a long title or a description of several lines. `sm` is 320px with the buttons side by side.

```tsx
import { AlertDialog, AlertDialogAction, AlertDialogCancel, AlertDialogContent, AlertDialogDescription, AlertDialogFooter, AlertDialogHeader, AlertDialogTitle, AlertDialogTrigger, Button } from "@coditas-ai/sunset-ui"

export default function AlertDialogSize() {
  return (
    <AlertDialog>
      <AlertDialogTrigger>
        <Button variant="secondary">Remove from batch</Button>
      </AlertDialogTrigger>
      <AlertDialogContent size="md">
        <AlertDialogHeader>
          <AlertDialogTitle>Remove 12 employees from the March onboarding batch?</AlertDialogTitle>
          <AlertDialogDescription>
            They lose access to the batch's sessions and their progress so far is kept. You can add them to another batch later.
          </AlertDialogDescription>
        </AlertDialogHeader>
        <AlertDialogFooter>
          <AlertDialogCancel>Cancel</AlertDialogCancel>
          <AlertDialogAction variant="destructive">Remove</AlertDialogAction>
        </AlertDialogFooter>
      </AlertDialogContent>
    </AlertDialog>
  )
}
```
