---
name: components/sonner.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/sonner.md.

# Sonner

Toast notifications that appear briefly over the page.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Toaster, ToastOptions, toast } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A live region: each toast is announced. Its actions are buttons.
- **Keyboard:** Alt+T (Option+T) moves focus to the toasts (Sonner's hotkey); Tab moves through their actions.
- **Notes:** Don't put the only copy of an action in a toast: it times out.

## Default

Render `<Toaster />` once; call `toast()` from anywhere.

```tsx
"use client"

import { Button, toast, Stack } from "@coditas-ai/sunset-ui"

// <Toaster /> is rendered once, near the root (this site renders one).
export default function SonnerDefault() {
  return (
    <Stack direction="row" justify="center" wrap gap={2}>
      <Button variant="secondary" onClick={() => toast("Event created", { description: "Friday, March 14 at 10:00" })}>Default</Button>
      <Button variant="secondary" onClick={() => toast.success("Saved", { action: { label: "Undo", onClick: () => {} } })}>Success with action</Button>
      <Button variant="secondary" onClick={() => toast.error("Couldn't save")}>Error</Button>
      <Button
        variant="secondary"
        onClick={() => toast.promise(new Promise((r) => setTimeout(r, 1200)), { loading: "Saving…", success: "Saved", error: "Failed" })}
      >
        Promise
      </Button>
    </Stack>
  )
}
```

#### Toaster

| Prop | Type | Default | Description |
|---|---|---|---|
| `toastOptions?` | `Omit<ToastOptions, "actionButtonStyle" \| "cancelButtonStyle" \| "className" \| "classNames" \| "descriptionClassName" \| "style" \| "unstyled">` | — | Defaults for every toast: sonner's `toastOptions`, without its styling hooks. |
| `width?` | `string \| number` | — | Each toast's width: a number in px or any CSS length. Default: 356px. `position` places the stack (default `"bottom-right"`); a toast with `duration: Infinity` stays until it is closed. |
| `closeButton?` | `boolean` | — | — |
| `containerAriaLabel?` | `string` | — | — |
| `customAriaLabel?` | `string` | — | — |
| `dir?` | `"auto" \| "ltr" \| "rtl"` | — | — |
| `duration?` | `number` | — | — |
| `expand?` | `boolean` | — | — |
| `gap?` | `number` | — | — |
| `hotkey?` | `string[]` | — | — |
| `icons?` | `ToastIcons` | — | — |
| `id?` | `string` | — | — |
| `invert?` | `boolean` | — | — |
| `mobileOffset?` | `Offset` | — | — |
| `offset?` | `Offset` | — | — |
| `position?` | `Position` | — | — |
| `richColors?` | `boolean` | — | — |
| `swipeDirections?` | `SwipeDirection[]` | — | — |
| `theme?` | `"dark" \| "light" \| "system"` | — | — |
| `visibleToasts?` | `number` | — | — |

#### ToastOptions

Options for a single toast: sonner's, without its styling hooks.

```ts
Omit<ExternalToast, "action" | "actionButtonStyle" | "cancel" | "cancelButtonStyle" | "className" | "classNames" | "descriptionClassName" | "style" | "unstyled"> & { action?: ReactNode | SunsetAction; cancel?: ReactNode | SunsetAction; }
```

#### toast

Shows a toast in the nearest `<Toaster>`. Sonner's `toast`, sealed: no per-toast `className`, `style`, `classNames` or `unstyled`, and no `toast.custom`, which renders content with none of the toast's own look. Richer content goes in `description`.

```ts
((message: titleT, data?: ToastOptions | undefined) => string | number) & { success: (message: titleT, data?: ToastOptions | undefined) => string | number; info: (message: titleT, data?: ToastOptions | undefined) => string | number; warning: (message: titleT, data?: ToastOptions | undefined) => string | number; error: (message: titleT, data?: ToastOptions | undefined) => string | number; message: (message: titleT, data?: ToastOptions | undefined) => string | number; loading: (message: titleT, data?: ToastOptions | undefined) => string | number; promise: <T>(promise: PromiseT<T>, data?: PromiseOptions<T> | undefined) => (string & { unwrap: () => Promise<T>; }) | (number & { unwrap: () => Promise<T>; }) | { unwrap: () => Promise<T>; }; dismiss: (id?: string | number | undefined) => string | number; }
```

## Width, position and staying open

`width` on Toaster sets each toast's width (a number in px or any CSS length; default 356px); `position` places the stack (default `"bottom-right"`). A toast with `duration: Infinity` stays until it is closed or dismissed with `toast.dismiss(id)`.

```tsx
"use client"

import { Button, toast, Stack } from "@coditas-ai/sunset-ui"

// The site's <Toaster /> is the default one; `width` and `position` are props on yours.
export default function SonnerOptions() {
  return (
    <Stack direction="row" justify="center" wrap gap={2}>
      <Button
        variant="secondary"
        onClick={() => {
          const id = toast("Export ready", { duration: Infinity, action: { label: "Download", onClick: () => toast.dismiss(id) } })
        }}
      >
        Stays until closed
      </Button>
    </Stack>
  )
}
```
