---
name: components/chain-of-thought.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/chain-of-thought.md.

# ChainOfThought

The working behind an answer: a card that opens into the steps, joined by a branching trail.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ChainOfThought } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A `button` with `aria-expanded` and the list of steps it shows.
- **Keyboard:** Tab reaches it; Enter or Space activates it.

## Default

Closed until the person opens it; it says how many steps there are. It renders nothing when `steps` is empty.

```tsx
import { ChainOfThought, Stack } from "@coditas-ai/sunset-ui"

export default function ChainOfThoughtDefault() {
  return (
    <Stack gap={3}>
      <ChainOfThought
        steps={[
          "Read the 9 open deals in the pipeline.",
          "Kept the ones with no activity in 14 days, which are the ones at risk this quarter.",
          "Sorted them by value.",
        ]}
      />
      <ChainOfThought steps={["Read the one record you asked about."]} />
    </Stack>
  )
}
```

#### ChainOfThought

The working behind an answer: an outlined card that says "3 steps to get this" and opens into the steps, joined by a git-branch style trail. Closed until the person opens it. Renders nothing when `steps` is empty.

| Prop | Type | Default | Description |
|---|---|---|---|
| `steps` | `string[]` | — | What was done to get the answer, in order. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
