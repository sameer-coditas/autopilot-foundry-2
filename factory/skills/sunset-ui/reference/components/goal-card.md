---
name: components/goal-card.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/goal-card.md.

# GoalCard

A goal and its progress: a title with an icon chip, the current figure out of the target, a ticked bar and a status line.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { GoalCard } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A card with a heading and a `progressbar` named by the goal's title.
- **Keyboard:** None of its own.

## Default

`current` and `target` are numbers: the figure shows `current` of `target` (with an optional `unit`) and the ticked bar fills to match. `status` is the line under the bar. Display only: nothing is computed.

```tsx
import { TargetIcon } from "@phosphor-icons/react/ssr"
import { GoalCard } from "@coditas-ai/sunset-ui"

export default function GoalCardDefault() {
  return (
    <GoalCard title="Quarterly deals" icon={<TargetIcon weight="duotone" />} current={14} target={20} unit="deals" status="On track, 12 days left" />
  )
}
```

#### GoalCard

A goal and how far along it is: a title with an icon chip, the current figure out of the target, a ticked Progress bar and a status line. Display only: pass the numbers in, nothing is computed here.

| Prop | Type | Default | Description |
|---|---|---|---|
| `as?` | `"div" \| "form" \| "section"` | `"div"` | The element it renders: `section` for a region of a page, `form` for a card that is a form (it then takes `onSubmit`). |
| `attention?` | `boolean` | `false` | Draws a 2px brand ring round the card, to call attention to it (a step to finish, a new result). |
| `current` | `number` | — | How far along: the large figure, and the bar's value. |
| `floating?` | `"bottom-right"` | `none` | `bottom-right` floats the card over the page, 24px from the screen's bottom-right corner, 340px wide (narrower on a small screen) and at most half the screen tall, scrolling inside when taller. For a panel that stays in view (issues, a chat). |
| `icon` | `ReactNode` | — | The icon in the title's 32px chip. |
| `size?` | `"default" \| "sm"` | `"default"` | `sm` tightens the card's spacing (16px instead of 24px) and shrinks the title text (16px instead of 24px). |
| `status?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | The line under the bar, such as "On track, 12 days left". |
| `surface?` | `"deep" \| "default"` | `"default"` | `deep` is a card with its own surface: one step darker than a normal card in dark, one step tinted in light. Text, badges and buttons inside follow it with no extra styling, and cards nested inside keep the normal surface. |
| `target` | `number` | — | The goal: shown as "of {target}", and the bar's full length. |
| `title` | `string` | — | The goal's name, in the card's title style. |
| `tone?` | `"destructive" \| "info" \| "success" \| "warning"` | — | Tints the card's background and outline for a state: `success`, `warning`, `info` or `destructive`. Default: none. Colours the bar: `neutral`, or a state: `success`, `warning`, `info` or `destructive`. Default: the primary colour. |
| `unit?` | `string` | `none` | A word after the target, such as `"hrs"` or `"deals"`. |
| `variant?` | `"default" \| "outline"` | `"default"` | `outline` is a card with a 1px border and no fill, blur or shadow: for grouping content inside another card (a day in an activity feed, a set of settings). It takes the colours of what it sits on. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Tone

`tone` colours the bar: `success` for a goal that is met, `warning` or `destructive` for one at risk.

```tsx
import { FlagIcon } from "@phosphor-icons/react/ssr"
import { GoalCard } from "@coditas-ai/sunset-ui"

export default function GoalCardTone() {
  return (
    <>
      <GoalCard title="Training hours" icon={<FlagIcon weight="duotone" />} current={40} target={40} unit="hrs" tone="success" status="Goal met" />
      <GoalCard title="Support backlog" icon={<FlagIcon weight="duotone" />} current={12} target={50} unit="tickets" tone="destructive" status="Behind, 3 days left" />
    </>
  )
}
```
