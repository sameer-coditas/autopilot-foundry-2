---
name: components/thinking-orb.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/thinking-orb.md.

# ThinkingOrb

An animated orb that shows an assistant listening, thinking or answering.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ThinkingOrb, MODE_DRAWS, ModeKey, OrbSize, OrbState, OrbTheme, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `img`, named for its state (or by its `aria-label`).
- **Keyboard:** None.

## States

Nine states, each its own animation. Several orbs on a page stay in step, and each pauses while off-screen or while the tab is hidden.

```tsx
import { ThinkingOrb, type OrbState } from "@coditas-ai/sunset-ui"

const STATES: OrbState[] = ["working", "searching", "solving", "listening", "connecting", "weaving", "composing", "breathing", "shaping"]

export default function ThinkingOrbStates() {
  return (
    <>
      {STATES.map((state) => (
        <div key={state} style={{ display: "grid", justifyItems: "center", gap: "0.375rem" }}>
          <ThinkingOrb state={state} />
          <span style={{ fontSize: "0.75rem" }}>{state}</span>
        </div>
      ))}
    </>
  )
}
```

#### ThinkingOrb

| Prop | Type | Default | Description |
|---|---|---|---|
| `paused?` | `boolean` | — | Freeze the animation on the current frame. |
| `size?` | `OrbSize` | — | Size preset — 64, 20 or 128 CSS px. Any other value (possible only from JavaScript) renders at the nearest preset, 64 for a non-number, and warns in development. |
| `speed?` | `number` | — | Animation speed multiplier on top of the preset's baked speed. |
| `state?` | `OrbState` | — | Which animation to show. |
| `theme?` | `OrbTheme` | — | Theme mode; `auto` detects from the host project. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MODE_DRAWS

Canvas painters, derived from the geometry. The 2D-canvas binding.

```ts
Record<ModeKey, ModeDraw>
```

#### ModeKey

```ts
"braid" | "globe" | "morph" | "orbits" | "ribbon" | "ring" | "rubik" | "wave" | "web"
```

#### OrbSize

Rendered size in CSS pixels. Two tuned presets ship: 64 (chat-avatar scale) and 20 (inline-text scale). Each carries its own dot count, dot size and speed tuning — they are separate designs, not a scale factor. 128 is the one exception (Sunset): the 64 design drawn at double scale, for empty states.

```ts
64 | 20 | 128
```

#### OrbState

The nine shipped states — each a hand-tuned animation: - `working` — particles on tilted orbits - `searching` — a scan meridian sweeps a dotted globe - `solving` — bands scramble in quarter turns, then click back - `listening` — a waveform rolls through latitude rings - `connecting` — a constellation wires itself, packets running the edges - `weaving` — three strands plait around the sphere - `composing` — an undulating multi-band sash - `breathing` — a face-on ring slowly morphing - `shaping` — a dotted outline morphs circle → triangle → square

```ts
"breathing" | "composing" | "connecting" | "listening" | "searching" | "shaping" | "solving" | "weaving" | "working"
```

#### OrbTheme

Theme mode.

```ts
"auto" | "dark" | "light"
```

#### Resolved

| Prop | Type | Default | Description |
|---|---|---|---|
| `mode` | `ModeKey` | — | — |
| `speed` | `number` | — | — |
| `opts` | `ModeOpts` | — | — |

#### STATE_TO_MODE

```ts
Record<OrbState, ModeKey>
```

#### ThinkingOrbProps

Props for the ThinkingOrb React component.

| Prop | Type | Default | Description |
|---|---|---|---|
| `state?` | `OrbState` | — | Which animation to show. |
| `size?` | `OrbSize` | — | Size preset — 64, 20 or 128 CSS px. Any other value (possible only from JavaScript) renders at the nearest preset, 64 for a non-number, and warns in development. |
| `theme?` | `OrbTheme` | — | Theme mode; `auto` detects from the host project. |
| `speed?` | `number` | — | Animation speed multiplier on top of the preset's baked speed. |
| `paused?` | `boolean` | — | Freeze the animation on the current frame. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### resolvePreset

Resolve a (state, size) pair to its mode + fully-scaled draw options.

```ts
(state: OrbState, size: DesignSize) => Resolved
```

## Sizes

Three sizes: `64` for an avatar, `20` for inline text and `128` for an empty state. 64 and 20 are tuned separately, not scaled; 128 is the 64 orb drawn twice as large. Other values are rejected by the types.

```tsx
import { ThinkingOrb, Stack } from "@coditas-ai/sunset-ui"

export default function ThinkingOrbSizes() {
  return (
    <Stack direction="row" align="center" gap={8}>
      <ThinkingOrb size={128} state="listening" />
      <ThinkingOrb size={64} state="composing" />
      <p style={{ margin: 0, display: "flex", alignItems: "center", gap: "0.375rem" }}>
        <ThinkingOrb size={20} state="composing" /> Thinking…
      </p>
    </Stack>
  )
}
```

## Theme

`auto` (the default) follows the nearest SunsetProvider's theme; without one, a `data-theme` or `dark`/`light` class on an ancestor, then the system setting. `dark` and `light` pin the ink colour for a known background.

```tsx
import { ThinkingOrb, Stack } from "@coditas-ai/sunset-ui"

export default function ThinkingOrbTheme() {
  return (
    <Stack direction="row" align="center" gap={6}>
      <div style={{ display: "grid", justifyItems: "center", gap: "0.375rem" }}>
        <ThinkingOrb state="weaving" />
        <span style={{ fontSize: "0.75rem" }}>auto: follows this frame&apos;s theme</span>
      </div>
      <div style={{ display: "grid", justifyItems: "center", gap: "0.375rem", padding: "var(--sunset-space-3)", borderRadius: "0.75rem", background: "#111" }}>
        <ThinkingOrb state="weaving" theme="dark" />
        <span style={{ fontSize: "0.75rem", color: "#eee" }}>theme=&quot;dark&quot;</span>
      </div>
      <div style={{ display: "grid", justifyItems: "center", gap: "0.375rem", padding: "var(--sunset-space-3)", borderRadius: "0.75rem", background: "#fafafa" }}>
        <ThinkingOrb state="weaving" theme="light" />
        <span style={{ fontSize: "0.75rem", color: "#111" }}>theme=&quot;light&quot;</span>
      </div>
    </Stack>
  )
}
```
