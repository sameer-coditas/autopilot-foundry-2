---
name: components/input-otp.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/input-otp.md.

# InputOTP

A one-time-code field, one box per character.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { InputOTP, InputOTPGroup, InputOTPSeparator, InputOTPSlot } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** One `textbox` (the slots are drawn for it).
- **Keyboard:** Tab reaches it; type or paste the code; Backspace deletes; arrows move between slots.
- **Notes:** Give it a visible label (Label or Field) or `aria-label`. Field ties the label, description and error to it; an error sets `aria-invalid` and is read with the field.

## Default

Slots are grouped; a separator can sit between groups.

```tsx
import { InputOTP, InputOTPGroup, InputOTPSeparator, InputOTPSlot } from "@coditas-ai/sunset-ui"

export default function InputOTPDefault() {
  return (
    <InputOTP maxLength={6} aria-label="One-time code">
      <InputOTPGroup>
        <InputOTPSlot index={0} />
        <InputOTPSlot index={1} />
        <InputOTPSlot index={2} />
      </InputOTPGroup>
      <InputOTPSeparator />
      <InputOTPGroup>
        <InputOTPSlot index={3} />
        <InputOTPSlot index={4} />
        <InputOTPSlot index={5} />
      </InputOTPGroup>
    </InputOTP>
  )
}
```

#### InputOTP

| Prop | Type | Default | Description |
|---|---|---|---|
| `maxLength` | `number` | — | — |
| `nonce?` | `string` | — | — |
| `noScriptCSSFallback?` | `string` | — | — |
| `onChange?` | `(newValue: string) => unknown` | — | — |
| `onComplete?` | `(...args: any[]) => unknown` | — | — |
| `pasteTransformer?` | `(pasted: string) => string` | — | — |
| `pushPasswordManagerStrategy?` | `"increase-width" \| "none"` | — | — |
| `textAlign?` | `"center" \| "left" \| "right"` | — | — |
| `value?` | `string` | — | — |
| … | | | Plus 304 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InputOTPGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InputOTPSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### InputOTPSlot

| Prop | Type | Default | Description |
|---|---|---|---|
| `index` | `number` | — | Which character of the code this slot shows, counting from 0. Must be less than InputOTP's `maxLength`. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
