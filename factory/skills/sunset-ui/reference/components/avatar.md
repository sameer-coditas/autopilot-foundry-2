---
name: components/avatar.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/avatar.md.

# Avatar

A person's picture, with initials when there's no picture.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Avatar, AvatarBadge, AvatarFallback, AvatarGroup, AvatarGroupCount, AvatarImage } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `img` named by its `alt`; the fallback initials are text.
- **Keyboard:** None.
- **Notes:** Always pass `alt`: `""` when the name is already beside it. Without it, development builds warn once.

## Default

A picture with a fallback, a status badge, and a group with an overflow count.

```tsx
import { Avatar, AvatarBadge, AvatarFallback, AvatarGroup, AvatarGroupCount, AvatarImage, Stack } from "@coditas-ai/sunset-ui"

// An inline picture, so the preview needs no network.
const PHOTO =
  "data:image/svg+xml," +
  encodeURIComponent('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40"><rect width="40" height="40" fill="#f59e0b"/><circle cx="20" cy="16" r="7" fill="#fff"/><rect x="8" y="26" width="24" height="14" rx="7" fill="#fff"/></svg>')

export default function AvatarDefault() {
  return (
    <Stack direction="row" align="center" gap={6}>
      <Avatar>
        <AvatarImage src={PHOTO} alt="Ada" />
        <AvatarFallback>CN</AvatarFallback>
      </Avatar>
      <Avatar>
        <AvatarFallback>AL</AvatarFallback>
        <AvatarBadge />
      </Avatar>
      <AvatarGroup>
        <Avatar><AvatarFallback>AB</AvatarFallback></Avatar>
        <Avatar><AvatarFallback>CD</AvatarFallback></Avatar>
        <Avatar><AvatarFallback>EF</AvatarFallback></Avatar>
        <AvatarGroupCount>+3</AvatarGroupCount>
      </AvatarGroup>
    </Stack>
  )
}
```

#### Avatar

| Prop | Type | Default | Description |
|---|---|---|---|
| `shape?` | `"circle" \| "square"` | `"circle"` | `circle`, or `square` with rounded corners; applies to the image and fallback too. |
| `size?` | `"default" \| "lg" \| "sm" \| "xl"` | `"default"` | Diameter: `sm` 24px, `default` 32px, `lg` 40px, `xl` 48px. The fallback text and badge scale with it. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AvatarBadge

| Prop | Type | Default | Description |
|---|---|---|---|
| `status?` | `"away" \| "busy" \| "offline" \| "online"` | — | Colours the dot for presence: `online` green, `away` amber, `busy` red, `offline` grey. Default: the primary colour. Give the person's status in text too. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AvatarFallback

| Prop | Type | Default | Description |
|---|---|---|---|
| `delayMs?` | `number` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AvatarGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AvatarGroupCount

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AvatarImage

| Prop | Type | Default | Description |
|---|---|---|---|
| `onLoadingStatusChange?` | `(status: ImageLoadingStatus) => void` | — | — |
| … | | | Plus 290 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Shape and size

`shape` is `circle` or `square`; `size` is `sm`, `default` or `lg`.

```tsx
import { Avatar, AvatarFallback, Stack } from "@coditas-ai/sunset-ui"

export default function AvatarShape() {
  return (
    <Stack gap={4}>
      {(["circle", "square"] as const).map((shape) => (
        <Stack direction="row" align="center" gap={4} key={shape}>
          {(["sm", "default", "lg"] as const).map((size) => (
            <Avatar key={size} shape={shape} size={size}>
              <AvatarFallback>{size === "sm" ? "S" : size === "lg" ? "L" : "D"}</AvatarFallback>
            </Avatar>
          ))}
          <span style={{ fontSize: "0.8125rem" }}>shape=&quot;{shape}&quot;, sm / default / lg</span>
        </Stack>
      ))}
    </Stack>
  )
}
```

## Extra large and status

`size="xl"` is 48px. `status` on AvatarBadge colours the dot: `online` green, `away` amber, `busy` red, `offline` grey. Say the status in text too, such as in a tooltip or the name's line.

```tsx
import { Avatar, AvatarBadge, AvatarFallback, Stack } from "@coditas-ai/sunset-ui"

export default function AvatarStatus() {
  return (
    <Stack direction="row" align="center" justify="center" gap={4}>
      <Avatar size="xl"><AvatarFallback>AL</AvatarFallback><AvatarBadge status="online" /></Avatar>
      <Avatar size="xl"><AvatarFallback>GH</AvatarFallback><AvatarBadge status="away" /></Avatar>
      <Avatar size="xl"><AvatarFallback>KJ</AvatarFallback><AvatarBadge status="busy" /></Avatar>
      <Avatar size="xl"><AvatarFallback>TB</AvatarFallback><AvatarBadge status="offline" /></Avatar>
    </Stack>
  )
}
```
