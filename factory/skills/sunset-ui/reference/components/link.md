---
name: components/link.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/link.md.

# Link

A text link for a sentence or a line of its own, underlined on hover.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Link } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `link`.
- **Keyboard:** Tab reaches it; Enter follows it.
- **Notes:** An external link says so in its name (it adds "opens in a new tab" for `target="_blank"`).

## Default

Renders an `<a>` and, like `Button` with `href`, goes through SunsetProvider's `navigate` for client-side routing. An `http(s)://` address opens in a new tab with `rel="noopener noreferrer"`; `target` and `rel` override that. For a link that looks like a button, use `Button` with `href`.

```tsx
import { Link } from "@coditas-ai/sunset-ui"

export default function LinkDefault() {
  return (
    <p style={{ margin: 0, fontSize: "0.875rem" }}>
      Read the <Link href="#terms">terms of service</Link> or the{" "}
      <Link href="https://github.com/coditas-ai">source on GitHub</Link>.
    </p>
  )
}
```

#### Link

A text link for use inside a sentence or on its own line. Renders an `<a>` with the primary colour, underlined on hover, and goes through SunsetProvider's `navigate` like Button's `href`. For a link that looks like a button, use `Button` with `href`.

| Prop | Type | Default | Description |
|---|---|---|---|
| `href` | `string` | — | Where the link goes. |
| … | | | Plus 285 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
