---
name: components/ai-icons.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/ai-icons.md.

# AI icons

Twelve icons for what an assistant does, on Phosphor's grid and Sunset's line.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { AiAgentIcon, AiBranchIcon, AiCitationIcon, AiContextIcon, AiHandoffIcon, AiInterruptIcon, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Hidden from screen readers (`aria-hidden`) unless `label` names it; then `img` with that name.
- **Keyboard:** None: an icon is never a control. Put it in a Button, which carries the name.
- **Notes:** In an icon-only Button, name the button (`aria-label`), not the icon.

## Default

Thinking, tool use, citation, source, agent, hand-off, voice, interrupt, regenerate, branch, memory and context: what Phosphor doesn't draw. Each is `Ai<Name>Icon`, drawn on Phosphor's 256 grid with the 24-unit line Sunset gives Phosphor icons, so they sit beside Phosphor's in a row. Duotone by default, like every picture icon in Sunset.

```tsx
import {
  AiAgentIcon,
  AiBranchIcon,
  AiCitationIcon,
  AiContextIcon,
  AiHandoffIcon,
  AiInterruptIcon,
  AiMemoryIcon,
  AiRegenerateIcon,
  AiSourceIcon,
  AiThinkingIcon,
  AiToolUseIcon,
  AiVoiceIcon,
  Grid,
  GridItem,
  Stack,
  Text,
} from "@coditas-ai/sunset-ui"

const ICONS = [
  ["Thinking", AiThinkingIcon],
  ["Tool use", AiToolUseIcon],
  ["Citation", AiCitationIcon],
  ["Source", AiSourceIcon],
  ["Agent", AiAgentIcon],
  ["Hand-off", AiHandoffIcon],
  ["Voice", AiVoiceIcon],
  ["Interrupt", AiInterruptIcon],
  ["Regenerate", AiRegenerateIcon],
  ["Branch", AiBranchIcon],
  ["Memory", AiMemoryIcon],
  ["Context", AiContextIcon],
] as const

export default function AiIconsDefault() {
  return (
    <Grid columns={4}>
      {ICONS.map(([name, Icon]) => (
        <GridItem key={name}>
          <Stack align="center" gap={2}>
            <Icon size={32} />
            <Text size="xs" tone="muted">{name}</Text>
          </Stack>
        </GridItem>
      ))}
    </Grid>
  )
}
```

#### AiAgentIcon

An agent, or the assistant itself.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiBranchIcon

Fork the conversation.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiCitationIcon

A quoted passage in an answer.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiContextIcon

What the model can see.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiHandoffIcon

Passing a task to a person or another agent.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiInterruptIcon

Stop the answer.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiMemoryIcon

What the assistant remembers.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiRegenerateIcon

Answer again.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiSourceIcon

A document an answer came from.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiThinkingIcon

The assistant is reasoning.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiToolUseIcon

The assistant is calling a tool.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

#### AiVoiceIcon

Voice input or output.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name. Without one, the icon is decorative and hidden from screen readers. |
| `size?` | `string \| number` | `"1em"` | Width and height, as Phosphor's `size`: a number of pixels or any CSS length. |
| `weight?` | `"duotone" \| "regular"` | — | `"duotone"` (the default, like every picture icon in Sunset) or `"regular"`, the line alone. |

## Weights and sizes

`weight="regular"` drops the 20% fill. `size` is Phosphor's: a number of pixels or any CSS length (default `1em`, so it follows the text). Inside a Button or a menu item the component sizes it. An icon is decorative unless you pass `label`, which makes it an image with that name.

```tsx
import { AiThinkingIcon, AiToolUseIcon, Button, Stack } from "@coditas-ai/sunset-ui"

export default function AiIconsWeightsSizes() {
  return (
    <Stack gap={4}>
      <Stack direction="row" align="center" gap={4}>
        <AiThinkingIcon size={48} />
        <AiThinkingIcon size={48} weight="regular" />
        <AiThinkingIcon size={24} />
        <AiThinkingIcon size={16} />
      </Stack>
      <Stack direction="row" gap={2}>
        <Button variant="secondary"><AiToolUseIcon /> Run tool</Button>
        <Button variant="ghost" square aria-label="Thinking"><AiThinkingIcon /></Button>
      </Stack>
    </Stack>
  )
}
```
