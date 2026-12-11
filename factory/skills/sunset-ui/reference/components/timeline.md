---
name: components/timeline.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/timeline.md.

# Timeline

A vertical timeline with a line and a dot per entry: a day's schedule, or an activity log.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Timeline, TimelineGroup, TimelineItem } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A list of entries.
- **Keyboard:** A clickable entry takes focus; Enter or Space activates it.
- **Notes:** A clickable entry keeps the listitem role (known exception, ACCESSIBILITY.md).

## Day

`variant="day"` (the default) is a schedule: `time` on the left, then the `title`, with the optional meta line as children. `TimelineGroup` adds a label such as "Morning" above a run of entries.

```tsx
import { Timeline, TimelineGroup, TimelineItem } from "@coditas-ai/sunset-ui"

export default function TimelineDay() {
  return (
    <Timeline variant="day">
      <TimelineGroup label="Morning">
        <TimelineItem time="09:00" title="Stand-up">
          Team room · 15 min
        </TimelineItem>
        <TimelineItem time="10:30" title="Design review">
          Dashboard cards · Room 4
        </TimelineItem>
      </TimelineGroup>
      <TimelineGroup label="Afternoon">
        <TimelineItem time="13:00" title="Customer call">
          Acme Corp · Video
        </TimelineItem>
        <TimelineItem time="16:00" title="Release check" />
      </TimelineGroup>
    </Timeline>
  )
}
```

#### Timeline

A vertical timeline with a line and a dot (or icon) per entry. `variant="day"` is a schedule: the time on the left, then the title and an optional meta line. `variant="log"` is an activity log: an icon or dot, who did what, an optional detail, and the timestamp on the right. The variant is set once, here; `TimelineItem` follows it.

| Prop | Type | Default | Description |
|---|---|---|---|
| `variant?` | `"day" \| "log"` | `"day"` | `day`: a schedule with the time on the left. `log`: an activity log with the timestamp on the right. |
| … | | | Plus 281 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TimelineGroup

A labelled run of entries inside a `Timeline`, such as "Morning" or "Yesterday". Put `TimelineItem`s inside it.

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `label` | `ReactNode` | — | The heading above the entries (12px, muted, uppercase). |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TimelineItem

One entry. `children` is the optional meta line (`day`) or detail (`log`); with `collapsible` it opens and closes, and can hold a nested `Timeline`.

| Prop | Type | Default | Description |
|---|---|---|---|
| `actor?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | `log` only: who did it, shown bold before the `title`. |
| `collapsible?` | `boolean` | `false` | The title becomes a button that opens and closes the `children` (a tool call's arguments and result). The children can hold a nested `Timeline` (same `variant`), which draws its own trail. Don't combine with `onClick`. |
| `current?` | `boolean` | `false` | Marks the latest or current entry: its dot is primary blue with a ring. |
| `defaultOpen?` | `boolean` | `false` | With `collapsible`: the entry starts open. |
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `the dot` | `log` only: an icon in a 24px circle instead of the dot. Muted, hidden from screen readers. |
| `onClick?` | `() => void` | `none` | Makes the entry a button that does this (open the submission). |
| `time?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | The time label: on the left in `day`, the timestamp on the right in `log`. Shown with equal-width digits. |
| `title` | `ReactNode` | — | `day`: the entry's title (medium weight). `log`: the action text, after the `actor`. |
| `tone?` | `"destructive" \| "gold" \| "info" \| "success" \| "violet" \| "warning"` | `grey` | The dot's (or icon circle's) colour, for the entry's kind: `success`, `warning`, `destructive`, `info`, `violet` or `gold`. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Log

`variant="log"` is an activity log: an `actor` in bold before the `title`, a `time` on the right, a dot or an `icon` on the line, and an optional detail as children.

```tsx
import { CheckCircleIcon, NotePencilIcon, UserPlusIcon } from "@phosphor-icons/react/ssr"
import { Timeline, TimelineItem } from "@coditas-ai/sunset-ui"

export default function TimelineLog() {
  return (
    <Timeline variant="log">
      <TimelineItem icon={<CheckCircleIcon />} actor="Asha Rao" title="approved the quote" time="10:42" />
      <TimelineItem icon={<NotePencilIcon />} actor="Dev Patel" title="edited the contract" time="09:15">
        Changed the payment terms from 30 to 45 days.
      </TimelineItem>
      <TimelineItem icon={<UserPlusIcon />} actor="Meera Shah" title="added Ravi Kulkarni as a reviewer" time="Yesterday" />
      <TimelineItem actor="System" title="created the account" time="Mon" />
    </Timeline>
  )
}
```

## Tone, current and click

`tone` colours an entry's dot (or icon circle) by its kind: `success`, `warning`, `destructive`, `info`, `violet` or `gold`. `current` marks the latest entry in primary blue with a ring. `onClick` makes the entry a button (Enter and Space too).

```tsx
import { Timeline, TimelineItem } from "@coditas-ai/sunset-ui"

export default function TimelineTone() {
  return (
    <Timeline variant="log">
      <TimelineItem actor="Asha" title="sent an offer" time="10:42" tone="success" current />
      <TimelineItem actor="Ben" title="scheduled the final interview" time="Yesterday" tone="info" />
      <TimelineItem actor="Chen" title="moved the candidate to screening" time="Mon" tone="violet" />
    </Timeline>
  )
}
```

## Expandable entries

`collapsible` turns the title into a button that opens and closes the entry's detail (the children), with a caret that turns when open; `defaultOpen` starts it open. The detail can hold a nested `Timeline` of the same variant, which draws its own trail inside the entry.

```tsx
import { Timeline, TimelineItem } from "@coditas-ai/sunset-ui"

export default function TimelineExpand() {
  return (
    <Timeline variant="log">
      <TimelineItem actor="Agent" title="called search_orders" time="10:42" tone="info" collapsible>
        Arguments: customer 4821, last 30 days. Result: 3 orders.
      </TimelineItem>
      <TimelineItem actor="Agent" title="started a sub-run: refund check" time="10:43" tone="violet" collapsible defaultOpen>
        <Timeline variant="log">
          <TimelineItem title="read the refund policy" time="10:43" />
          <TimelineItem title="asked for approval" time="10:44" tone="warning" />
          <TimelineItem title="approved by Asha" time="10:46" tone="success" />
        </Timeline>
      </TimelineItem>
      <TimelineItem actor="Agent" title="sent the reply" time="10:47" current />
    </Timeline>
  )
}
```
