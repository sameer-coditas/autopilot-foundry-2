---
name: components/toggle-group.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/toggle-group.md.

# ToggleGroup

A set of toggles where one, or several, can be on.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ToggleGroup, ToggleGroupItem } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `group` of toggle buttons (`aria-pressed`, or `radio` when only one can be on).
- **Keyboard:** Tab enters the group; arrows move between items; Space or Enter turns one on or off.

## Default

`type="single"` allows one item on at a time, `"multiple"` any number.

```tsx
import {
  TextAlignCenterIcon,
  TextAlignLeftIcon,
  TextAlignRightIcon,
} from "@phosphor-icons/react/ssr"
import { ToggleGroup, ToggleGroupItem, Stack } from "@coditas-ai/sunset-ui"

export default function ToggleGroupDefault() {
  return (
    <Stack align="center" gap={4}>
      <ToggleGroup type="single" defaultValue="left" aria-label="Alignment">
        <ToggleGroupItem value="left" aria-label="Left"><TextAlignLeftIcon weight="duotone" /></ToggleGroupItem>
        <ToggleGroupItem value="center" aria-label="Center"><TextAlignCenterIcon weight="duotone" /></ToggleGroupItem>
        <ToggleGroupItem value="right" aria-label="Right"><TextAlignRightIcon weight="duotone" /></ToggleGroupItem>
      </ToggleGroup>
      <ToggleGroup type="multiple" variant="outline" spacing={0} defaultValue={["b"]} aria-label="Formatting">
        <ToggleGroupItem value="b">Bold</ToggleGroupItem>
        <ToggleGroupItem value="i">Italic</ToggleGroupItem>
        <ToggleGroupItem value="u">Underline</ToggleGroupItem>
      </ToggleGroup>
    </Stack>
  )
}
```

#### ToggleGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `overflow?` | `"none" \| "scroll" \| "wrap"` | — | When the items don't fit the width: `wrap` puts the rest on the next line; `scroll` keeps one line that scrolls sideways (no scrollbar shown). Default: `"none"` (one line that can overflow). |
| `size?` | `"default" \| "lg" \| "sm"` | — | Size for every item, as for Toggle. When set, it overrides each item's own `size`. |
| `spacing?` | `number` | `2` | Gap between items in 4px steps (`2` = 8px). `0` joins them into one segmented control with shared borders and square inner corners. |
| `variant?` | `"default" \| "outline"` | — | Variant for every item, as for Toggle. When set, it overrides each item's own `variant`. |
| `defaultValue?` | `string \| string[]` | — | The value of the item that is pressed when initially rendered. Use `defaultValue` if you do not need to control the state of a toggle group. The value of the items that are pressed when initially rendered. Use `defaultValue` if you do not need to control the state of a toggle group. |
| `dir?` | `Direction` | — | — |
| `disabled?` | `boolean` | — | Whether the group is disabled from user interaction. |
| `loop?` | `boolean` | — | — |
| `onValueChange?` | `((value: string) => void) \| ((value: string[]) => void)` | — | The callback that fires when the value of the toggle group changes. The callback that fires when the state of the toggle group changes. |
| `orientation?` | `"horizontal" \| "vertical"` | — | — |
| `rovingFocus?` | `boolean` | — | Whether the group should maintain roving focus of its buttons. |
| `type` | `"multiple" \| "single"` | — | — |
| `value?` | `string \| string[]` | — | The controlled stateful value of the item that is pressed. The controlled stateful value of the items that are pressed. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ToggleGroupItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"default" \| "lg" \| "sm"` | `"default"` | As for Toggle. Ignored when the ToggleGroup sets its own `size`. |
| `variant?` | `"default" \| "outline"` | `"default"` | As for Toggle. Ignored when the ToggleGroup sets its own `variant`. |
| `value` | `string` | — | A string value for the toggle group item. All items within a toggle group should use a unique value. |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Many items

`overflow="wrap"` puts the items that don't fit on the next line; `overflow="scroll"` keeps one line that scrolls sideways, with no scrollbar shown.

```tsx
import { Stack, ToggleGroup, ToggleGroupItem } from "@coditas-ai/sunset-ui"

const TAGS = ["All", "Design", "Engineering", "Marketing", "Sales", "Support", "Finance"]

export default function ToggleGroupOverflow() {
  return (
    <Stack gap={4}>
      <ToggleGroup type="single" defaultValue="All" variant="outline" overflow="wrap" aria-label="Team, wrapping">
        {TAGS.map((t) => <ToggleGroupItem key={t} value={t}>{t}</ToggleGroupItem>)}
      </ToggleGroup>
      <ToggleGroup type="single" defaultValue="All" variant="outline" overflow="scroll" aria-label="Team, scrolling">
        {TAGS.map((t) => <ToggleGroupItem key={t} value={t}>{t}</ToggleGroupItem>)}
      </ToggleGroup>
    </Stack>
  )
}
```
