---
name: components/kbd.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/kbd.md.

# Kbd

Shows a keyboard key or shortcut.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Kbd, KbdGroup } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `kbd` text.
- **Keyboard:** None.

## Default

Keys combine in a group.

```tsx
import { Kbd, KbdGroup } from "@coditas-ai/sunset-ui"

export default function KbdDefault() {
  return (
    <p style={{ margin: 0 }}>
      Press{" "}
      <KbdGroup>
        <Kbd>⌘</Kbd>
        <Kbd>K</Kbd>
      </KbdGroup>{" "}
      to search, or <Kbd>Esc</Kbd> to close.
    </p>
  )
}
```

#### Kbd

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### KbdGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
