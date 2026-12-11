---
name: components/user-badge.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/user-badge.md.

# UserBadge

A person as a 24px badge: a picture or initials, with an optional name and online ring.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { UserBadge } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content: avatar and name.
- **Keyboard:** None.

## Default

`src` is the picture; without it, or when it fails to load, the first letters of the first two words of `name` show. `online` draws a green 2px ring inside the circle; the badge stays 24px.

```tsx
import { UserBadge, Stack } from "@coditas-ai/sunset-ui"

export default function UserBadgeDefault() {
  return (
    <Stack direction="row" align="center" gap={4}>
      <UserBadge name="Asha Rao" />
      <UserBadge name="Asha Rao" online />
      <UserBadge name="Jean-Luc Picard" />
    </Stack>
  )
}
```

#### UserBadge

A person as a 24px badge: their picture, or their initials when there is none. `badge-name` adds their name and a line under it beside the badge.

| Prop | Type | Default | Description |
|---|---|---|---|
| `name` | `string` | — | The person's name: the source of the initials, the picture's alt text and (in `badge-name`) the visible name. |
| `online?` | `boolean` | `false` | Draws a green 2px ring inside the circle (the badge stays 24px). |
| `src?` | `string` | `none` | The picture's URL. Without it, or if it fails to load, the initials show. |
| `subtitle?` | `string` | `none` | A muted line under the name. Shown in `badge-name` only. |
| `variant?` | `"badge" \| "badge-name"` | `"badge"` | `badge` is the 24px circle alone; `badge-name` adds the name and `subtitle` beside it, truncated to fit. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## With a name

`variant="badge-name"` adds the name (13px, semibold) and `subtitle` (12px, muted) beside the badge. Both truncate.

```tsx
import { UserBadge, Stack } from "@coditas-ai/sunset-ui"

export default function UserBadgeName() {
  return (
    <Stack gap={4}>
      <UserBadge variant="badge-name" name="Asha Rao" subtitle="Account executive" online />
      <UserBadge variant="badge-name" name="A name that is much too long to fit" subtitle="So is this line under it, and both truncate" />
    </Stack>
  )
}
```
