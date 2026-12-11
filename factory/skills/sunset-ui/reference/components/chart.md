---
name: components/chart.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/chart.md.

# Chart

Themed charts built from recharts parts, with Sunset's tooltip and legend.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ChartContainer, ChartLegend, ChartLegendContent, ChartTooltip, ChartTooltipContent, ChartConfig } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- useChart must be used within a <ChartContainer />

## Accessibility

- **Roles:** An SVG drawing.
- **Keyboard:** None.
- **Notes:** Put the figures in text near the chart (a caption, a table or a summary): the drawing alone isn't read.

## Default

You compose the chart from recharts' parts (install recharts yourself); ChartContainer themes it, and ChartTooltip and ChartLegend take Sunset's content.

```tsx
"use client"

import { Bar, BarChart, CartesianGrid, XAxis } from "recharts"
import { ChartContainer, ChartLegend, ChartLegendContent, ChartTooltip, ChartTooltipContent, type ChartConfig } from "@coditas-ai/sunset-ui"

const data = [
  { month: "Jan", desktop: 186, mobile: 80 },
  { month: "Feb", desktop: 305, mobile: 200 },
  { month: "Mar", desktop: 237, mobile: 120 },
  { month: "Apr", desktop: 173, mobile: 190 },
]
const config = {
  desktop: { label: "Desktop", color: "var(--sunset-chart-1)" },
  mobile: { label: "Mobile", color: "var(--sunset-chart-2)" },
} satisfies ChartConfig

export default function ChartDefault() {
  return (
    <ChartContainer config={config} height={220}>
      <BarChart data={data} accessibilityLayer>
        <CartesianGrid vertical={false} />
        <XAxis dataKey="month" tickLine={false} axisLine={false} />
        <ChartTooltip content={<ChartTooltipContent />} />
        <ChartLegend content={<ChartLegendContent />} />
        <Bar dataKey="desktop" fill="var(--color-desktop)" radius={4} />
        <Bar dataKey="mobile" fill="var(--color-mobile)" radius={4} />
      </BarChart>
    </ChartContainer>
  )
}
```

#### ChartContainer

| Prop | Type | Default | Description |
|---|---|---|---|
| `config` | `ChartConfig` | — | Label, colour and optional icon for each data series, keyed by the series' `dataKey`. Each colour becomes a `--color-<key>` CSS variable you can use in the chart (`fill="var(--color-desktop)"`). Give `theme: { light, dark }` instead of `color` to switch with Sunset's theme. Tooltips and legends read their labels and icons from here. |
| `height?` | `string \| number` | — | Fixed height (number = px, or any CSS length string). Recharts' ResponsiveContainer needs a resolved ancestor height to render at all — without this or minHeight, it falls back to a 16:9 aspect ratio. |
| `initialDimension?` | `{ width: number; height: number; }` | `320×200` | The size the chart renders at before its container has been measured (on the server and the first client render). |
| `minHeight?` | `string \| number` | — | Minimum height, letting the chart grow past it. Takes precedence over the aspect-ratio fallback the same way `height` does. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ChartLegend

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `HorizontalAlignmentType` | — | — |
| `content?` | `ContentType` | — | Renders the content of the legend. |
| `formatter?` | `Formatter` | — | Function to customize how content is serialized before rendering. |
| `height?` | `string \| number` | — | Height of the legend. Accept CSS style string values like `100%` or `fit-content`, or number values like `400`. |
| `iconSize?` | `number` | — | The size of icon in each legend item. |
| `iconType?` | `LegendType` | — | The type of icon in each legend item. |
| `inactiveColor?` | `string` | — | The color of the icon when the item is inactive. |
| `itemSorter?` | `LegendItemSorter` | — | Sorts Legend items. Defaults to `value` which means it will sort alphabetically by the label. |
| `layout?` | `"auto" \| CartesianLayout` | — | The layout of legend items inside the legend container. |
| `offset?` | `number` | — | The offset to the specified `position`. Direction of the offset depends on the position. |
| `onBBoxUpdate?` | `(box: ElementOffset \| null) => void` | — | — |
| `onClick?` | `(data: LegendPayload, index: number, event: MouseEvent<HTMLElement, MouseEvent>) => void` | — | The customized event handler of click on the items in this group |
| `onMouseEnter?` | `(data: LegendPayload, index: number, event: MouseEvent<HTMLElement, MouseEvent>) => void` | — | The customized event handler of mouseenter on the items in this group |
| `onMouseLeave?` | `(data: LegendPayload, index: number, event: MouseEvent<HTMLElement, MouseEvent>) => void` | — | The customized event handler of mouseleave on the items in this group |
| `payloadUniqBy?` | `UniqueOption<LegendPayload>` | — | — |
| `portal?` | `HTMLElement` | — | If portal is defined, then Legend will use this element as a target for rendering using React Portal. |
| `position?` | `CartesianPosition` | — | The position of the legend relative to the chart. If this is defined, it overrides `align` and `verticalAlign`. |
| `verticalAlign?` | `VerticalAlignmentType` | — | — |
| `width?` | `string \| number` | — | Width of the legend. Accept CSS style string values like `100%` or `fit-content`, or number values like `400`. |
| … | | | Plus 211 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ChartLegendContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `hideIcon?` | `boolean` | `false` | Show the plain colour swatch even for series whose `config` entry has an `icon`. |
| `nameKey?` | `string` | — | Which `config` key to use for each entry's label and icon, when it isn't the series' `dataKey`. |
| `align?` | `HorizontalAlignmentType` | — | — |
| `formatter?` | `Formatter` | — | Function to customize how content is serialized before rendering. |
| `iconSize?` | `number` | — | The size of icon in each legend item. |
| `iconType?` | `LegendType` | — | The type of icon in each legend item. |
| `inactiveColor?` | `string` | — | The color of the icon when the item is inactive. |
| `layout?` | `CartesianLayout` | — | The layout of legend items inside the legend container. |
| `payload?` | `readonly LegendPayload[]` | — | DefaultLegendContent.payload is omitted from Legend props. A custom payload can be passed here if desired, or it can be passed from the Legend "content" callback. |
| `verticalAlign?` | `VerticalAlignmentType` | — | — |
| … | | | Plus 280 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ChartTooltip

| Prop | Type | Default | Description |
|---|---|---|---|
| `cursor?` | `boolean` | `true` | Draw the highlight behind the hovered point: a muted band on bar charts, a line on line and area charts. `false` hides it. |
| `active?` | `boolean` | — | If true, then Tooltip is always displayed, once an activeIndex is set by mouse over, or programmatically. If false, then Tooltip is never displayed. If undefined, Recharts will control when the Tooltip displays. This includes mouse and keyboard controls. |
| `allowEscapeViewBox?` | `AllowInDimension` | — | This option allows the tooltip to extend beyond the viewBox of the chart itself. |
| `animationDuration?` | `number` | — | Specifies the duration of animation, the unit of this option is ms. |
| `animationEasing?` | `EasingInput` | — | The type of easing function. |
| `axisId?` | `AxisId` | — | Tooltip always attaches itself to the "Tooltip" axis. Which axis is it? Depends on the layout: - horizontal layout -> X axis - vertical layout -> Y axis - radial layout -> radial axis - centric layout -> angle axis |
| `content?` | `ContentType<ValueType, NameType>` | — | Renders the content of the tooltip. |
| `defaultIndex?` | `string \| number` | — | — |
| `filterNull?` | `boolean` | — | When an item of the payload has value null or undefined, this item won't be displayed. |
| `formatter?` | `Formatter<ValueType, NameType> & ((value: ValueType, name: NameType, item: TooltipPayloadEntry, index: number, payload: TooltipPayload) => ReactNode \| [...])` | — | Function to customize the value in the tooltip. If you return an array, the first entry will be the formatted "value", and the second entry will be the formatted "name" |
| `includeHidden?` | `boolean` | — | If true, the tooltip will display information about hidden series. Defaults to false. Interacting with the hide property of Area, Bar, Line, Scatter. |
| `isAnimationActive?` | `boolean \| "auto"` | — | If set false, animation of tooltip will be disabled. If set "auto", the animation will be disabled in SSR and will respect the user's prefers-reduced-motion system preference for accessibility. |
| `itemSorter?` | `TooltipItemSorter<ValueType, NameType> & TooltipItemSorter` | — | Sorts tooltip items. Defaults to 'name' which means it sorts alphabetically by graphical item `name` property. |
| `labelFormatter?` | `((label: ReactNode, payload: readonly Payload<ValueType, NameType>[]) => ReactNode) & ((label: ReactNode, payload: TooltipPayload) => ReactNode)` | — | The formatter function of label in tooltip. |
| `offset?` | `number \| Coordinate` | — | The offset size between the position of tooltip and the mouse cursor position. When a number is provided, the same offset is applied to both x and y axes. |
| `payloadUniqBy?` | `UniqueOption<TooltipPayloadEntry>` | — | — |
| `portal?` | `HTMLElement` | — | If portal is defined, then Tooltip will use this element as a target for rendering using React Portal: https://react.dev/reference/react-dom/createPortal |
| `position?` | `Partial<Coordinate>` | — | If this field is set, the tooltip will be displayed at the specified position regardless of the mouse position. |
| `reverseDirection?` | `AllowInDimension` | — | — |
| `separator?` | `string` | — | The separator between name and value. |
| `shared?` | `boolean` | — | Defines whether the tooltip is reacting to the current data point, or to all data points at the current axis coordinate. |
| `trigger?` | `TooltipTrigger` | — | If `hover` then the Tooltip shows on mouse enter and hides on mouse leave. |
| `useTranslate3d?` | `boolean` | — | — |

#### ChartTooltipContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `cursor?` | `boolean` | `true` | Draw the highlight behind the hovered point: a muted band on bar charts, a line on line and area charts. `false` hides it. |
| `hideIndicator?` | `boolean` | `false` | Hide the colour marker beside each value. |
| `hideLabel?` | `boolean` | `false` | Hide the tooltip's heading (the hovered x-axis value). |
| `indicator?` | `"dashed" \| "dot" \| "line"` | `"dot"` | Shape of the colour marker: `dot` (10px square), `line` (a 4px bar the height of the row) or `dashed` (a dashed outline). With a single series and `line` or `dashed`, the heading moves beside the marker. |
| `labelKey?` | `string` | — | Which `config` key to use for the heading's label. Without it, a string heading is looked up in `config` by its own value. |
| `nameKey?` | `string` | — | Which `config` key to use for each row's name and icon, when it isn't the series' own `name`/`dataKey` (e.g. a field in your data). |
| `active?` | `boolean` | — | If true, then Tooltip is always displayed, once an activeIndex is set by mouse over, or programmatically. If false, then Tooltip is never displayed. If undefined, Recharts will control when the Tooltip displays. This includes mouse and keyboard controls. |
| `allowEscapeViewBox?` | `AllowInDimension` | — | This option allows the tooltip to extend beyond the viewBox of the chart itself. |
| `animationDuration?` | `number` | — | Specifies the duration of animation, the unit of this option is ms. |
| `animationEasing?` | `EasingInput` | — | The type of easing function. |
| `axisId?` | `AxisId` | — | Tooltip always attaches itself to the "Tooltip" axis. Which axis is it? Depends on the layout: - horizontal layout -> X axis - vertical layout -> Y axis - radial layout -> radial axis - centric layout -> angle axis |
| `content?` | `ContentType<ValueType, NameType> & string` | — | Renders the content of the tooltip. |
| `defaultIndex?` | `string \| number` | — | — |
| `filterNull?` | `boolean` | — | When an item of the payload has value null or undefined, this item won't be displayed. |
| `formatter?` | `Formatter<ValueType, NameType> & ((value: ValueType, name: NameType, item: TooltipPayloadEntry, index: number, payload: TooltipPayload) => ReactNode \| [...]) & Formatter<...>` | — | Function to customize the value in the tooltip. If you return an array, the first entry will be the formatted "value", and the second entry will be the formatted "name" |
| `includeHidden?` | `boolean` | — | If true, the tooltip will display information about hidden series. Defaults to false. Interacting with the hide property of Area, Bar, Line, Scatter. |
| `isAnimationActive?` | `boolean \| "auto"` | — | If set false, animation of tooltip will be disabled. If set "auto", the animation will be disabled in SSR and will respect the user's prefers-reduced-motion system preference for accessibility. |
| `itemSorter?` | `(TooltipItemSorter<ValueType, NameType> & TooltipItemSorter) & TooltipItemSorter<ValueType, TooltipNameType>` | — | Sorts tooltip items. Defaults to 'name' which means it sorts alphabetically by graphical item `name` property. |
| `labelFormatter?` | `((label: ReactNode, payload: readonly Payload<ValueType, NameType>[]) => ReactNode) & ((label: ReactNode, payload: TooltipPayload) => ReactNode) & ((label: ReactNode, payload: readonly Payload<...>[]) => ReactNode)` | — | The formatter function of label in tooltip. |
| `offset?` | `number \| Coordinate` | — | The offset size between the position of tooltip and the mouse cursor position. When a number is provided, the same offset is applied to both x and y axes. |
| `payload?` | `readonly Payload<ValueType, TooltipNameType>[]` | — | — |
| `payloadUniqBy?` | `UniqueOption<TooltipPayloadEntry>` | — | — |
| `portal?` | `HTMLElement` | — | If portal is defined, then Tooltip will use this element as a target for rendering using React Portal: https://react.dev/reference/react-dom/createPortal |
| `position?` | `Partial<Coordinate>` | — | If this field is set, the tooltip will be displayed at the specified position regardless of the mouse position. |
| `reverseDirection?` | `AllowInDimension` | — | — |
| `separator?` | `string` | — | The separator between name and value. |
| `shared?` | `boolean` | — | Defines whether the tooltip is reacting to the current data point, or to all data points at the current axis coordinate. |
| `trigger?` | `TooltipTrigger` | — | If `hover` then the Tooltip shows on mouse enter and hides on mouse leave. |
| `useTranslate3d?` | `boolean` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ChartConfig

```ts
{ [x: string]: { label?: ReactNode; icon?: ComponentType<{}> | undefined; } & ({ color?: string | undefined; theme?: undefined; } | { color?: undefined; theme: Record<"dark" | "light", string>; }); }
```

## Height and minHeight

ChartContainer's `height` fixes the chart's height; `minHeight` sets a floor and lets it grow with its container. A number (px) or any CSS length.

```tsx
"use client"

import { Area, AreaChart, XAxis } from "recharts"
import { ChartContainer, type ChartConfig, Stack } from "@coditas-ai/sunset-ui"

const data = [{ d: 1, v: 3 }, { d: 2, v: 7 }, { d: 3, v: 5 }, { d: 4, v: 9 }]
const config = { v: { label: "Visits", color: "var(--sunset-chart-3)" } } satisfies ChartConfig

export default function ChartHeight() {
  return (
    <Stack gap={4}>
      <p style={{ margin: 0, fontSize: "0.75rem" }}>height=&#123;120&#125;</p>
      <ChartContainer config={config} height={120}>
        <AreaChart data={data}>
          <XAxis dataKey="d" hide />
          <Area dataKey="v" fill="var(--color-v)" stroke="var(--color-v)" />
        </AreaChart>
      </ChartContainer>
      <p style={{ margin: 0, fontSize: "0.75rem" }}>minHeight=&quot;12rem&quot;</p>
      <ChartContainer config={config} minHeight="12rem">
        <AreaChart data={data}>
          <XAxis dataKey="d" hide />
          <Area dataKey="v" fill="var(--color-v)" stroke="var(--color-v)" />
        </AreaChart>
      </ChartContainer>
    </Stack>
  )
}
```
