---
name: components/stat-card.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/stat-card.md.

# StatCard

A KPI tile: a large figure, its label and a supporting line, with an optional change badge and icon.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { StatCard, StatCardRow } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `StatCard` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** Plain content; its progress bar is a `progressbar` named by the card's label; `rows` is a description list.
- **Keyboard:** A row that scrolls sideways takes focus so arrows scroll it; arrow buttons are named. An `action` is its own Tab stop.
- **Notes:** Name an icon-only `action` (`aria-label`).

## Default

`value` comes first, then `label` and `description`. `change` adds a badge in the top-right corner; hover or focus it for the sentence in `change.description`, which is also its accessible label. `icon` sits at the top left.

```tsx
import { BriefcaseIcon } from "@phosphor-icons/react/ssr"
import { StatCard, formatCompact } from "@coditas-ai/sunset-ui"

export default function StatCardDefault() {
  return (
    <StatCard
      icon={<BriefcaseIcon weight="duotone" />}
      value={formatCompact(4820000, { currency: "USD" })}
      label="Open pipeline"
      description="38 deals in progress"
      change={{ pct: 5, description: "Open pipeline is up 5% on last month: $4.82M now, $4.59M a month ago." }}
    />
  )
}
```

#### StatCard

A KPI tile: a large figure with its label and a supporting line, an optional change badge in the top-right corner and an optional icon. At least 200px wide and fills the height of its cell. The figure and label stay on one line (cut with an ellipsis); the supporting line wraps.

| Prop | Type | Default | Description |
|---|---|---|---|
| `action?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A control at the top right (a DropdownMenu of actions, a small icon Button): a KPI card you can act on. After the change badge when both are set. Not on a tile with `href` or `onClick` (a control can't sit inside a link). |
| `change?` | `{ pct: number; lowerIsBetter?: boolean \| undefined; description?: string \| undefined; }` | — | The change on the previous period, as a badge in the top-right corner: `+5%`, `0%` or `-14%` (one decimal at most). Green when it is good news, red when bad, grey for 0; `lowerIsBetter` flips that for figures like open risks. `description` is a sentence shown in a tooltip on hover or focus and read out as the badge's label. |
| `description?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | A supporting line under the label (14px, muted). |
| `href?` | `string` | — | Makes the whole tile a link to this address, with a hover and a focus ring. |
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | An icon, muted and hidden from screen readers: above the figure, or with `iconPlacement="right"` at the right of it. |
| `iconPlacement?` | `"right" \| "top"` | `"top"` | Where the icon sits: `top` (above the figure, at the left) or `right` (beside the figure and label). |
| `iconSize?` | `"default" \| "lg"` | `"default"` | `default` 20px or `lg` 32px. |
| `label` | `ReactNode` | — | What the figure measures, under it (16px, muted). |
| `loading?` | `boolean` | `false` | Shows grey bars in place of the figure, label and supporting line while the numbers load; the tile keeps its size. |
| `onClick?` | `() => void` | — | Makes the whole tile a button (apply a filter, open a panel); Enter and Space press it. |
| `progress?` | `number` | `none` | A share of a whole, 0 to 100, shown as a thin bar under the figure (MISA-G014). |
| `rows?` | `{ label: ReactNode; value: ReactNode; }[]` | `none` | Supporting figures under the main one, each a label and a value on one line, below a divider ("Target 1.2M", "Last year 980K"). |
| `target?` | `string` | — | Where the link opens (with `href`), e.g. `"_blank"`. |
| `tone?` | `"destructive" \| "info" \| "success" \| "warning"` | `none` | What the figure means: `success`, `warning`, `destructive` or `info` draws a 3px line in that colour along the top and tints the figure and the icon (BENTO-G026, MISA-G013). |
| `value` | `ReactNode` | — | The figure itself, in the heading font at 28px with equal-width digits. Format it first, for example with `formatCompact`. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### formatCompact

A large amount in short form: `4820000` → `4.82M`, and with `currency: "USD"` → `$4.82M`. Up to 2 decimals, the narrow currency symbol, and the suffix always in `en-US` (`K`, `M`, `B`).

```ts
(value: number, { currency }?: { currency?: string | undefined; } | undefined) => string
```

## Change

`pct` shows as `+5%`, `0%` or `-14%` (one decimal at most). A rise is green and a fall red; `lowerIsBetter` flips that for figures like open risks. 0 is grey.

```tsx
import { StatCard, Stack } from "@coditas-ai/sunset-ui"

export default function StatCardChange() {
  return (
    <Stack direction="row" wrap gap={4}>
      <div style={{ width: "12.5rem" }}><StatCard value="212" label="Customers" change={{ pct: 12.34 }} /></div>
      <div style={{ width: "12.5rem" }}><StatCard value="9" label="Deals lost" change={{ pct: -14 }} /></div>
      <div style={{ width: "12.5rem" }}><StatCard value="31" label="Open risks" change={{ pct: -14, lowerIsBetter: true }} /></div>
      <div style={{ width: "12.5rem" }}><StatCard value="7" label="Tasks due" change={{ pct: 40, lowerIsBetter: true }} /></div>
      <div style={{ width: "12.5rem" }}><StatCard value="64" label="Meetings" change={{ pct: 0 }} /></div>
    </Stack>
  )
}
```

## A row of tiles

`StatCardRow` holds the tiles. Up to 6 are visible at once, all the same width and height; with more, the row scrolls sideways and a fade at its right edge says so (it goes at the end of the scroll in browsers with scroll-driven animation, and stays elsewhere). A tile is never under 200px, so a narrow row shows fewer than 6. Every tile has the same parts in the same order: `icon`, `value`, `label`, `description`, with `change` in the corner. A tile without an `icon` gets the icon's space when another tile in the row has one, so the figures line up. `formatCompact` shortens the amounts.

```tsx
import { BriefcaseIcon, CheckSquareIcon, HeartIcon, TrendUpIcon, UsersIcon, WarningIcon } from "@phosphor-icons/react/ssr"
import { StatCard, StatCardRow, formatCompact } from "@coditas-ai/sunset-ui"

export default function StatCardRowPreview() {
  return (
    <StatCardRow>
      <StatCard icon={<BriefcaseIcon weight="duotone" />} value={formatCompact(4820000, { currency: "USD" })} label="Open pipeline" description="38 deals" change={{ pct: 5 }} />
      <StatCard icon={<TrendUpIcon weight="duotone" />} value={formatCompact(1460000, { currency: "USD" })} label="Commit" description="12 deals" change={{ pct: 0 }} />
      <StatCard icon={<HeartIcon weight="duotone" />} value="212" label="Customers" description="4 new this month" change={{ pct: 2.5 }} />
      <StatCard icon={<WarningIcon weight="duotone" />} value="9" label="Open risks" description="3 are high" change={{ pct: 30, lowerIsBetter: true }} />
      <StatCard icon={<CheckSquareIcon weight="duotone" />} value="17" label="Tasks due" description="This week" change={{ pct: -14, lowerIsBetter: true }} />
      <StatCard icon={<UsersIcon weight="duotone" />} value="64" label="Meetings" description="Next 7 days" />
      <StatCard value="3" label="Renewals" description="No icon: still lines up" />
    </StatCardRow>
  )
}
```

#### StatCardRow

A row of StatCards, 12px apart, all the same height and width. With 6 or fewer, the tiles share the row's full width (each at least 200px, or `minTileWidth`). With more than 6, the row scrolls sideways and a fade at its right edge says there is more; it goes as you reach the end. Tiles with no `icon` line up with the ones that have one.

| Prop | Type | Default | Description |
|---|---|---|---|
| `arrows?` | `boolean` | `false` | Round arrow buttons over the row's ends page a row that scrolls sideways, one screenful at a time. Each shows only while there is more that way. |
| `children` | `ReactNode` | — | The `StatCard`s. |
| `minTileWidth?` | `200 \| 250` | `200` | The narrowest a tile gets, in px: `200`, or `250` for tiles with long labels. |
| `wrap?` | `boolean` | `false` | On a narrow screen the tiles drop to as many columns as fit (each at least 160px, or `minTileWidth` if 250) instead of scrolling sideways. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Filling the row

With 6 tiles or fewer, the tiles share the row's full width equally (each at least 200px), so the row has no gap at its end. With more than 6, the row scrolls (above). The gap between tiles is 12px.

```tsx
import { CheckSquareIcon, HeartIcon, TrendUpIcon, WarningIcon } from "@phosphor-icons/react/ssr"
import { StatCard, StatCardRow } from "@coditas-ai/sunset-ui"

export default function StatCardFill() {
  return (
    <StatCardRow>
      <StatCard icon={<TrendUpIcon weight="duotone" />} value="76%" label="Average score" description="Q4 so far" change={{ pct: 3 }} />
      <StatCard icon={<CheckSquareIcon weight="duotone" />} value="312" label="Reviews done" description="Of 421" change={{ pct: 12 }} />
      <StatCard icon={<WarningIcon weight="duotone" />} value="18" label="At risk" description="Under 50%" change={{ pct: -10, lowerIsBetter: true }} />
      <StatCard icon={<HeartIcon weight="duotone" />} value="4.2" label="Engagement" description="Out of 5" />
    </StatCardRow>
  )
}
```

## Tone, progress, links and loading

`tone` (`success`, `warning`, `destructive`, `info`) draws a 3px line in that colour along the top and tints the figure and icon. `progress` (0 to 100) is a thin bar under the figure, for a share of a whole. `href` makes the tile a link and `onClick` a button. `loading` shows grey bars until the numbers arrive. `iconPlacement="right"` and `iconSize="lg"` put a 32px icon beside the figure. The supporting line wraps instead of being cut. `wrap` on StatCardRow drops the tiles to as many columns as fit (each at least 160px) instead of scrolling sideways.

```tsx
import { ClockIcon, CurrencyInrIcon, UsersIcon } from "@phosphor-icons/react/ssr"
import { StatCard, StatCardRow } from "@coditas-ai/sunset-ui"

export default function StatCardTone() {
  return (
    <StatCardRow wrap>
      <StatCard label="Collected" value="₹4.82M" tone="success" progress={72} description="72% of the year's expected revenue" icon={<CurrencyInrIcon />} />
      <StatCard label="Overdue" value="₹0.9M" tone="destructive" progress={18} description="18% of what is outstanding" icon={<ClockIcon />} href="#overdue" />
      <StatCard label="On the bench" value="34" icon={<UsersIcon />} iconPlacement="right" iconSize="lg" description="People not on a billable project this week" />
      <StatCard label="Unbilled" value="0" loading />
    </StatCardRow>
  )
}
```

## Actions and supporting figures

`action` puts a control at the top right, after the change badge: a DropdownMenu of actions or a small icon Button. `rows` adds supporting figures under a divider, each a label and a value on one line. Not on a tile with `href` or `onClick`: a control can't sit inside a link.

```tsx
import { Button, StatCard } from "@coditas-ai/sunset-ui"
import { DotsThreeIcon } from "@phosphor-icons/react/ssr"

export default function StatCardKpi() {
  return (
    <div style={{ width: "17.5rem" }}>
      <StatCard
        value="1.1M"
        label="Revenue this quarter"
        change={{ pct: 8 }}
        action={
          <Button variant="ghost" size="xsmall" square aria-label="Revenue actions">
            <DotsThreeIcon />
          </Button>
        }
        rows={[
          { label: "Target", value: "1.2M" },
          { label: "Same quarter last year", value: "980K" },
        ]}
      />
    </div>
  )
}
```

## Arrows and wider tiles

`arrows` on StatCardRow puts round arrow buttons over the ends of a row that scrolls sideways; each pages the row a screenful at a time, and shows only while there is more that way. `minTileWidth={250}` makes 250px the narrowest a tile gets (instead of 200px), for long labels.

```tsx
import { StatCard, StatCardRow } from "@coditas-ai/sunset-ui"

export default function StatCardArrows() {
  return (
    <StatCardRow arrows minTileWidth={250}>
      <StatCard value="140" label="Vendors invited to the onboarding portal" />
      <StatCard value="96" label="Vendors who submitted their company profile" />
      <StatCard value="71" label="Documents verified by the compliance team" />
      <StatCard value="38" label="Vendors waiting for a background check" />
      <StatCard value="24" label="Contracts sent for signature this quarter" />
      <StatCard value="19" label="Vendors approved and ready to invoice" />
      <StatCard value="7" label="Applications rejected after review" />
      <StatCard value="3" label="Vendors blocked for missing tax documents" />
    </StatCardRow>
  )
}
```
