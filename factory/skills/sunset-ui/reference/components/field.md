---
name: components/field.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/field.md.

# Field

Lays out a label, control, description and error as one form field.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Field, FieldContent, FieldDescription, FieldError, FieldGroup, FieldLabel, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Groups a label, control, description and error; FieldSet is a `group` named by its legend.
- **Keyboard:** None of its own.
- **Notes:** The description and error are read with the control (`aria-describedby`); an error sets `aria-invalid`.

## Default

Fields stack in groups and sets; a field label can also wrap a choice as a card.

```tsx
import {
  Checkbox,
  Field,
  FieldContent,
  FieldDescription,
  FieldError,
  FieldGroup,
  FieldLabel,
  FieldLegend,
  FieldSeparator,
  FieldSet,
  FieldTitle,
  Input,
} from "@coditas-ai/sunset-ui"

export default function FieldDefault() {
  return (
    <FieldSet>
      <FieldLegend>Your profile</FieldLegend>
      <FieldDescription>Shown on your public page.</FieldDescription>
      <FieldGroup>
        <Field>
          <FieldLabel htmlFor="name">Full name</FieldLabel>
          <Input id="name" placeholder="Ada Lovelace" />
        </Field>
        <Field data-invalid>
          <FieldLabel htmlFor="mail">Email</FieldLabel>
          <Input id="mail" aria-invalid defaultValue="ada@" />
          <FieldError errors={[{ message: "Enter a full email address." }]} />
        </Field>
        <FieldSeparator />
        <FieldLabel>
          <Field orientation="horizontal">
            <Checkbox defaultChecked aria-label="Newsletter" />
            <FieldContent>
              <FieldTitle>Newsletter</FieldTitle>
              <FieldDescription>One email a month.</FieldDescription>
            </FieldContent>
          </Field>
        </FieldLabel>
      </FieldGroup>
    </FieldSet>
  )
}
```

#### Field

| Prop | Type | Default | Description |
|---|---|---|---|
| `orientation?` | `"horizontal" \| "responsive" \| "vertical"` | `"vertical"` | `vertical` stacks the label above the control; `horizontal` puts them on one row (e.g. a checkbox with its label); `responsive` is vertical until the surrounding FieldGroup is at least 448px wide, then horizontal (it only switches inside a FieldGroup). |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### FieldContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### FieldDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### FieldError

| Prop | Type | Default | Description |
|---|---|---|---|
| `errors?` | `({ message?: string \| undefined; } \| undefined)[]` | — | Validation errors to show, in the shape react-hook-form and Zod produce. Duplicate messages are removed; one message shows as text, several as a bulleted list. Renders nothing when empty. Ignored if you pass children. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### FieldGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### FieldLabel

| Prop | Type | Default | Description |
|---|---|---|---|
| `required?` | `boolean` | `false` | Adds a red `*` after the label. The star is decorative (hidden from screen readers): mark the control itself `required` so assistive tech hears it. |
| … | | | Plus 280 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### FieldLegend

| Prop | Type | Default | Description |
|---|---|---|---|
| `required?` | `boolean` | `false` | Adds a red `*` after the legend, as FieldLabel's `required` does. The star is decorative (hidden from screen readers): mark the controls themselves `required`. |
| `variant?` | `"label" \| "legend"` | `"legend"` | `legend` is a 16px heading for a fieldset; `label` is 14px, to match a field label. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### FieldSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### FieldSet

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 281 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### FieldTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Required

`required` on FieldLabel, or on FieldLegend for a group of controls, adds a red `*`. The star is decorative and hidden from screen readers, so also set `required` on the control.

```tsx
import { Field, FieldDescription, FieldGroup, FieldLabel, FieldLegend, FieldSet, Input, Label, RadioGroup, RadioGroupItem } from "@coditas-ai/sunset-ui"

export default function FieldRequired() {
  return (
    <FieldGroup>
      <Field>
        <FieldLabel htmlFor="req-name" required>Full name</FieldLabel>
        <Input id="req-name" required placeholder="Ada Lovelace" />
      </Field>
      <FieldSet>
        <FieldLegend variant="label" required>Contact by</FieldLegend>
        <RadioGroup defaultValue="email" required>
          <Field orientation="horizontal">
            <RadioGroupItem value="email" id="req-email" />
            <Label htmlFor="req-email">Email</Label>
          </Field>
          <Field orientation="horizontal">
            <RadioGroupItem value="phone" id="req-phone" />
            <Label htmlFor="req-phone">Phone</Label>
          </Field>
        </RadioGroup>
      </FieldSet>
      <Field>
        <FieldLabel htmlFor="req-note">Note</FieldLabel>
        <Input id="req-note" />
        <FieldDescription>Optional.</FieldDescription>
      </Field>
    </FieldGroup>
  )
}
```

## Linked for you, and react-hook-form

Field ties its label, description and error to the control: the label's `for`, the control's `aria-describedby` and, while a FieldError shows, `aria-invalid`. Only what you haven't set yourself is filled in. With react-hook-form, spread `register(...)` on the control and pass `errors={[errors.name]}` to FieldError.

```tsx
"use client"

import * as React from "react"
import { Button, Field, FieldDescription, FieldError, FieldLabel, Input } from "@coditas-ai/sunset-ui"

// With react-hook-form: spread `register("email", rules)` on the Input and pass the field's error to FieldError.
//   const { register, handleSubmit, formState: { errors } } = useForm<{ email: string }>()
//   <Input {...register("email", { required: "Enter your work email." })} />
//   <FieldError errors={[errors.email]} />
// Field ties the label, description and error to the input itself. This preview stands in for the form state.
export default function FieldReactHookForm() {
  const [email, setEmail] = React.useState("")
  const [error, setError] = React.useState<string | undefined>()
  return (
    <form
      style={{ width: "20rem", display: "grid", gap: "var(--sunset-space-4)" }}
      onSubmit={(event) => {
        event.preventDefault()
        setError(email.includes("@") ? undefined : "Enter your work email.")
      }}
    >
      <Field>
        <FieldLabel>Email</FieldLabel>
        <Input value={email} onChange={(event) => setEmail(event.target.value)} />
        <FieldDescription>We send the invite here.</FieldDescription>
        <FieldError errors={[error ? { message: error } : undefined]} />
      </Field>
      <Button type="submit">Send invite</Button>
    </form>
  )
}
```
