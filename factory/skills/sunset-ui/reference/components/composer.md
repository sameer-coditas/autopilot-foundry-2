---
name: components/composer.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/composer.md.

# Composer

The message box of a chat interface: text, actions and a send button.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Composer, ComposerAction, ComposerSubmitButton, ComposerTextarea, ComposerToolbar } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- <this component /> must be used inside <Composer />

## Accessibility

- **Roles:** A `textbox` in a group, with named action buttons; the submit button reads "Send message".
- **Keyboard:** Enter sends; Shift+Enter adds a line (with `submitOn="mod-enter"`, Cmd/Ctrl+Enter sends and Enter adds a line); Tab reaches the actions.
- **Notes:** Label the textarea (`aria-label`) when no visible label names it.

## Default

Enter sends, Shift+Enter adds a line. Uncontrolled, it clears itself after sending; controlled, set `value` back to an empty string in `onSubmit`.

```tsx
"use client"

import * as React from "react"
import { PaperclipIcon } from "@phosphor-icons/react/ssr"
import { Composer, ComposerAction, ComposerSubmitButton, ComposerTextarea, ComposerToolbar, toast, Stack } from "@coditas-ai/sunset-ui"

export default function ComposerDefault() {
  const [sent, setSent] = React.useState<string[]>([])
  return (
    <Stack gap={3}>
      {sent.map((m, i) => (
        <p key={i} style={{ margin: 0 }}>You: {m}</p>
      ))}
      <Composer onSubmit={(text) => setSent((s) => [...s, text])}>
        <ComposerTextarea placeholder="Ask anything… (Enter sends, Shift+Enter adds a line)" />
        <ComposerToolbar>
          <ComposerAction aria-label="Attach a file" onClick={() => toast("Attach a file")}>
            <PaperclipIcon weight="duotone" />
          </ComposerAction>
          <ComposerSubmitButton />
        </ComposerToolbar>
      </Composer>
    </Stack>
  )
}
```

#### Composer

A chat input: a growing textarea, a toolbar for actions and a submit button. Enter sends; Shift+Enter is a new line.

| Prop | Type | Default | Description |
|---|---|---|---|
| `children` | `ReactNode` | — | The composer's parts: a ComposerTextarea, usually followed by a ComposerToolbar. |
| `defaultValue?` | `string` | `""` | The starting text when `value` isn't controlled. |
| `disabled?` | `boolean` | `false` | Disable the textarea and submit button, and ignore Enter. |
| `onSubmit?` | `(value: string) => void` | — | Called with the text when the user presses Enter (without Shift) or the submit button. Not called if the text is only whitespace, or while `disabled`. Receives the text as typed, not trimmed. An uncontrolled Composer clears itself afterwards. |
| `onValueChange?` | `(value: string) => void` | — | Called with the new text on every keystroke, controlled or not. |
| `shadow?` | `boolean` | `true` | The composer's small shadow; `false` leaves only its border, for a composer on a card. |
| `submitOn?` | `"enter" \| "mod-enter"` | `"enter"` | `enter` sends on Enter (Shift+Enter for a new line); `mod-enter` sends only on Cmd+Enter (Ctrl+Enter on Windows and Linux), so Enter makes a new line. |
| `value?` | `string` | — | The textarea's text, when controlled. Pair with `onValueChange`: set without it, the textarea ignores typing. After a submit, a controlled Composer does not clear itself; set this back to `""` in `onSubmit` if you want it cleared. |
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComposerAction

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"icon-sm" \| "icon-xs" \| "sm" \| "xs"` | `"icon-sm"` | Size, as for InputGroupButton: `xs`, `sm`, `icon-xs` (24px square) or `icon-sm` (32px square). |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "secondary"` | `"ghost"` | Visual style, as for Button's `variant`. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComposerSubmitButton

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | A visible label, such as "Start", in place of the arrow; the button is then a text button. Without it: an arrow named "Send message". |
| `size?` | `"icon-sm" \| "icon-xs" \| "sm" \| "xs"` | — | Size, as for InputGroupButton: `xs`, `sm`, `icon-xs` (24px square) or `icon-sm` (32px square). Default: `"icon-sm"`, or `"sm"` with a `label`. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "secondary"` | `"default"` | Visual style, as for Button's `variant`. |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComposerTextarea

| Prop | Type | Default | Description |
|---|---|---|---|
| `rows?` | `number` | — | The field's starting height in lines, such as `8` for a tall compose box; it still grows as you type. Without it the field starts at about two lines. |
| … | | | Plus 291 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComposerToolbar

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Send with Cmd+Enter

`submitOn="mod-enter"` sends only on Cmd+Enter (Ctrl+Enter on Windows and Linux), so Enter makes a new line: for longer messages and notes.

```tsx
"use client"

import * as React from "react"
import { Composer, ComposerSubmitButton, ComposerTextarea, ComposerToolbar, Stack } from "@coditas-ai/sunset-ui"

export default function ComposerSubmitOn() {
  const [sent, setSent] = React.useState<string[]>([])
  return (
    <Stack gap={3}>
      {sent.map((m, i) => (
        <p key={i} style={{ margin: 0, whiteSpace: "pre-wrap" }}>You: {m}</p>
      ))}
      <Composer submitOn="mod-enter" onSubmit={(text) => setSent((s) => [...s, text])}>
        <ComposerTextarea placeholder="Write a longer note… (Cmd+Enter sends)" />
        <ComposerToolbar>
          <span />
          <ComposerSubmitButton />
        </ComposerToolbar>
      </Composer>
    </Stack>
  )
}
```

## Tall field, labelled button, no shadow

`rows` on ComposerTextarea sets its starting height in lines (it still grows as you type), for a compose screen. `label` on ComposerSubmitButton shows a word such as "Start" in place of the arrow. `shadow={false}` on Composer leaves only its border, for a composer on a card. Toolbar buttons at `icon-sm` are 32px squares.

```tsx
import { PaperclipIcon } from "@phosphor-icons/react/ssr"
import { Composer, ComposerAction, ComposerSubmitButton, ComposerTextarea, ComposerToolbar } from "@coditas-ai/sunset-ui"

export default function ComposerOptions() {
  return (
    <Composer shadow={false} defaultValue="Acme Corp: expand into two new regions next year.">
      <ComposerTextarea rows={6} aria-label="Brief" />
      <ComposerToolbar>
        <ComposerAction aria-label="Attach files">
          <PaperclipIcon />
        </ComposerAction>
        <ComposerSubmitButton label="Start" />
      </ComposerToolbar>
    </Composer>
  )
}
```
