---
name: components/stepper.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/stepper.md.

# Stepper

Shows where the user is in a sequence of steps.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Step, Stepper } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** An ordered list; the current step has `aria-current="step"`; a completed one is read as "complete".
- **Keyboard:** A clickable step is a button: Tab and Enter.

## Default

Each `Step` is `complete`, `current` or `upcoming`; the current one gets `aria-current="step"`. Add a `caption` for a line of detail.

```tsx
import { Step, Stepper } from "@coditas-ai/sunset-ui"

export default function StepperDefault() {
  return (
    <Stepper>
    <Step status="complete" label="Account" caption="Done" />
    <Step status="current" label="Profile" caption="In progress" />
    <Step label="Review" caption="Not started" />
  </Stepper>
  )
}
```

#### Step

| Prop | Type | Default | Description |
|---|---|---|---|
| `caption?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | A line of detail under the label. |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Sub-steps: `Step`s nested under this one. |
| `label` | `ReactNode` | — | The step's name. |
| `onClick?` | `MouseEventHandler<HTMLButtonElement>` | `not clickable` | Makes the marker and label a button that calls this. |
| `status?` | `"complete" \| "current" \| "upcoming"` | `"upcoming"` | `complete` shows a check, `current` is the step the user is on (`aria-current="step"`), `upcoming` is not reached yet. |
| `tone?` | `"destructive" \| "info" \| "success" \| "warning"` | `none` | Colours the marker for a state: `success`, `warning`, `info` or `destructive`. |
| `viewing?` | `boolean` | `false` | The step on screen, when it isn't the one in progress (the user went back to look at an earlier step): its label is underlined, in the primary colour. `status` still says how far the work is. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### Stepper

| Prop | Type | Default | Description |
|---|---|---|---|
| `compact?` | `boolean` | `false` | Horizontal only: steps take only the width of their label instead of at least 160px each, so more fit in a row. |
| `numbered?` | `boolean` | `false` | Numbers the markers of steps not yet complete (1, 2, 3…) instead of a dot or an empty circle. Top-level steps only. |
| `orientation?` | `"horizontal" \| "vertical"` | `"horizontal"` | `horizontal` lays the steps in a row (it scrolls sideways when they don't fit); `vertical` stacks them with the caption and sub-steps under the label. |
| … | | | Plus 281 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Compact

`compact` lets each step take only the width of its label instead of at least 160px, so more steps fit in a row.

```tsx
import { Step, Stepper } from "@coditas-ai/sunset-ui"

export default function StepperCompact() {
  return (
    <Stepper compact>
      <Step status="complete" label="Account" />
      <Step status="current" label="Profile" />
      <Step label="Review" />
      <Step label="Done" />
    </Stepper>
  )
}
```

## Vertical, with sub-steps

`orientation="vertical"` stacks the steps; nest `Step`s inside a step for sub-steps.

```tsx
import { Step, Stepper } from "@coditas-ai/sunset-ui"

export default function StepperVertical() {
  return (
    <Stepper orientation="vertical">
    <Step status="complete" label="Account" />
    <Step status="current" label="Profile" caption="Add your details">
      <Step status="complete" label="Name" />
      <Step status="current" label="Photo" />
    </Step>
    <Step label="Review" />
  </Stepper>
  )
}
```

## Numbers and the step on screen

`numbered` shows 1, 2, 3… in the markers of steps not yet complete. `viewing` marks the step on screen when it isn't the one in progress, such as when the user goes back to check an earlier step: its label underlined, in the primary colour.

```tsx
import { Step, Stepper } from "@coditas-ai/sunset-ui"

export default function StepperNumbered() {
  return (
    <Stepper numbered>
      <Step status="complete" viewing label="Details" caption="On screen" onClick={() => {}} />
      <Step status="complete" label="Team" onClick={() => {}} />
      <Step status="current" label="Payment" caption="In progress" onClick={() => {}} />
      <Step label="Review" />
    </Stepper>
  )
}
```
