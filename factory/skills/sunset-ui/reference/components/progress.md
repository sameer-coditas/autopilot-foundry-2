---
name: components/progress.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/progress.md.

# Progress

Shows how far a task has got.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Progress } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `progressbar` with `aria-valuenow`.
- **Keyboard:** None.
- **Notes:** Name it (`aria-label`) when no visible label sits next to it.

## Default

A value from 0 to 100; 0 is empty.

```tsx
import { Progress, Stack } from "@coditas-ai/sunset-ui"

export default function ProgressDefault() {
  return (
    <Stack gap={4}>
      <Progress value={25} aria-label="25%" />
      <Progress value={66} aria-label="66%" />
    </Stack>
  )
}
```

#### Progress

| Prop | Type | Default | Description |
|---|---|---|---|
| `target?` | `number` | — | A goal on the bar: a mark at this value (same scale as `value`). Bars only. |
| `tone?` | `"destructive" \| "info" \| "neutral" \| "success" \| "warning"` | — | Colours the bar: `neutral`, or a state: `success`, `warning`, `info` or `destructive`. Default: the primary colour. |
| `variant?` | `"circular" \| "default" \| "ticked"` | — | `ticked` draws the bar as thin vertical stripes, 12px tall; `circular` a 40px ring, with any children in its middle. Default: `"default"` (a solid 4px bar). |
| `getValueLabel?` | `(value: number, max: number) => string` | — | — |
| `max?` | `number` | — | — |
| `value?` | `number` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Tone

`tone` colours the bar: neutral, or a state: success, warning, info or destructive.

```tsx
import { Progress, Stack } from "@coditas-ai/sunset-ui"

export default function ProgressTone() {
  return (
    <Stack gap={4}>
      <Progress value={90} tone="neutral" aria-label="Neutral, 90%" />
      <Progress value={80} tone="success" aria-label="Success, 80%" />
      <Progress value={60} tone="warning" aria-label="Warning, 60%" />
      <Progress value={40} tone="info" aria-label="Info, 40%" />
      <Progress value={20} tone="destructive" aria-label="Destructive, 20%" />
    </Stack>
  )
}
```

## Ticked

`variant="ticked"` draws the bar as thin vertical stripes, 12px tall. The unlit stripes are a faint copy of the lit ones. Tones work too.

```tsx
import { Progress, Stack } from "@coditas-ai/sunset-ui"

export default function ProgressTicked() {
  return (
    <Stack gap={4}>
      <Progress variant="ticked" value={72} aria-label="72%" />
      <Progress variant="ticked" value={60} tone="success" aria-label="Success, 60%" />
      <Progress variant="ticked" value={40} tone="warning" aria-label="Warning, 40%" />
      <Progress variant="ticked" value={25} tone="neutral" aria-label="Neutral, 25%" />
      <Progress variant="ticked" value={0} aria-label="Empty" />
    </Stack>
  )
}
```

## Circular and a target

`variant="circular"` is a 40px ring, with any children (a percentage) in its middle. `target` puts a mark on a bar at a goal, on the same scale as `value`.

```tsx
import { Progress, Stack } from "@coditas-ai/sunset-ui"

export default function ProgressCircular() {
  return (
    <Stack gap={6}>
      <Stack direction="row" align="center" gap={4}>
        <Progress variant="circular" value={25} aria-label="Profile complete">25%</Progress>
        <Progress variant="circular" value={70} tone="success" aria-label="Tasks done">70%</Progress>
        <Progress variant="circular" value={90} tone="warning" aria-label="Storage used" />
      </Stack>
      <Progress value={55} target={80} aria-label="Sales against an 80% target" />
    </Stack>
  )
}
```
