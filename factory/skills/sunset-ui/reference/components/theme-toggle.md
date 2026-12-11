---
name: components/theme-toggle.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/theme-toggle.md.

# ThemeToggle

A button that switches the page between light and dark. Off in this release: it renders nothing, and apps show the theme their SunsetProvider sets.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ThemeToggle } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `button`, named by its `aria-label`.
- **Keyboard:** Tab reaches it; Enter or Space activates it.

## Default

Off in this release: Sunset's maintainer turns it on in a later version. When it's on, it sets the theme of the SunsetProvider it's in; give the provider a `storageKey` to remember the choice.

```tsx
import { SunsetProvider, ThemeToggle } from "@coditas-ai/sunset-ui"

export default function ThemeToggleDefault() {
  return (
    <SunsetProvider theme="light">
      <ThemeToggle />
    </SunsetProvider>
  )
}
```

#### ThemeToggle

A button that switches the page between light and dark. It sets the theme of the `SunsetProvider` it's in, and the provider's `storageKey` (if any) keeps the choice.

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 285 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
