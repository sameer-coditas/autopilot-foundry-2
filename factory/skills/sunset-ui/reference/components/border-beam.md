---
name: components/border-beam.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/border-beam.md.

# BorderBeam

A beam of light that travels around its content's border.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { BorderBeam, BorderBeamColorSequence, BorderBeamSize, BorderBeamTone } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A wrapper: the beam is drawn in CSS and isn't read; its children keep their roles.
- **Keyboard:** None of its own.

## Default

Draws attention to an active element, such as a composer that's generating. `tone`, `size`, `duration` and `colors` shape the beam; `active={false}` pauses it.

```tsx
import { BorderBeam, Button, Stack } from "@coditas-ai/sunset-ui"

export default function BorderBeamDefault() {
  return (
    <Stack direction="row" align="center" justify="center" wrap gap={6}>
      <BorderBeam radius="12px">
        <div style={{ width: "13.75rem", padding: "1.25rem" }}>Colorful, the default</div>
      </BorderBeam>
      <BorderBeam radius="12px" tone="ocean" size="sm" duration="3s">
        <div style={{ width: "13.75rem", padding: "1.25rem" }}>Ocean, small, 3s a lap</div>
      </BorderBeam>
      <BorderBeam radius="9999px" tone="mono" size="line">
        <Button variant="ghost">A pill</Button>
      </BorderBeam>
    </Stack>
  )
}
```

#### BorderBeam

| Prop | Type | Default | Description |
|---|---|---|---|
| `active?` | `boolean` | `true` | `false` pauses the beam where it is (it stays visible). |
| `colors?` | `BorderBeamColorSequence` | — | One to three CSS colours for the beam, overriding `tone`. With fewer than three, the last colour is repeated. |
| `duration?` | `string` | — | Time for one lap of the border, as a CSS time (`"4s"`, `"800ms"`). Default: `"4s"`. Must be written in `s` or `ms` for `speed` to apply. |
| `intensity?` | `number` | `1` | Opacity multiplier for the beam and its glow: `0.5` is half as strong. Values above about `1.1` have no further visible effect. |
| `length?` | `number` | `24` | How much of the border the beam covers, as a percentage from 1 to 100 (clamped). |
| `radius?` | `string` | — | Corner radius of the beam's track, as a CSS length (`"12px"`, `"9999px"` for a pill). The content follows it. Default: inherited from the parent element. |
| `size?` | `BorderBeamSize` | `"md"` | Beam thickness and glow: `sm` 1px with a 6px glow, `md` 2px/10px, `line` 1px with no glow, `pulse-inner` 2px/4px, `pulse-outside` 2px/16px. |
| `speed?` | `number` | `1` | Multiplier on the lap speed: `2` laps twice as fast, `0.5` half as fast. Has no effect unless `duration` is in `s` or `ms`. |
| `tone?` | `BorderBeamTone` | `"colorful"` | Beam palette: `colorful` (magenta → cyan → amber), `mono` (the theme's foreground colour), `ocean` (teal/blue) or `sunset` (red/orange/pink). Ignored when `colors` is set. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BorderBeamColorSequence

```ts
readonly [string] | readonly [string, string] | readonly [string, string, string]
```

#### BorderBeamSize

```ts
"line" | "md" | "pulse-inner" | "pulse-outside" | "sm"
```

#### BorderBeamTone

```ts
"colorful" | "mono" | "ocean" | "sunset"
```
