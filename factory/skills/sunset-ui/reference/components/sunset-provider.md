---
name: components/sunset-provider.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/sunset-provider.md.

# SunsetProvider

The root every Sunset component needs: theme, style scope, portal container and tooltips.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { SunsetProvider, ResolvedSunsetTheme, SunsetContrast, SunsetTheme, … } from "@coditas-ai/sunset-ui"
```

## Accessibility

- **Roles:** None of its own.
- **Keyboard:** None.
- **Notes:** `contrast="aa"` raises boundaries to 3:1 and text on the brand colour to 4.5:1 (WCAG 2.2 AA in full); the default look is AA except those (see ACCESSIBILITY.md).

## Default

Wrap your app, or the part of it that uses Sunset, once.

```tsx
"use client"

import * as React from "react"
import { Button, SunsetProvider, useSunsetTheme, type SunsetTheme, Stack } from "@coditas-ai/sunset-ui"

function CurrentTheme() {
  return <p style={{ margin: 0 }}>Resolved theme: {useSunsetTheme()}</p>
}

export default function SunsetProviderDefault() {
  const [theme, setTheme] = React.useState<SunsetTheme>("light")
  return (
    <SunsetProvider theme={theme}>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center", gap: "var(--sunset-space-3)", padding: "var(--sunset-space-6)" }}>
        <CurrentTheme />
        <Stack direction="row" gap={2}>
          {(["light", "dark", "system"] as const).map((t) => (
            <Button key={t} variant={t === theme ? "default" : "secondary"} size="small" onClick={() => setTheme(t)}>
              {t}
            </Button>
          ))}
        </Stack>
      </div>
    </SunsetProvider>
  )
}
```

#### SunsetProvider

| Prop | Type | Default | Description |
|---|---|---|---|
| `background?` | `boolean` | `true` | Paints the provider's area in `--sunset-background`. Set it to false when Sunset sits inside a page that keeps its own background (a screen not yet migrated), so no Sunset-coloured block shows behind Sunset's parts. |
| `canvas?` | `boolean` | `false` | Paints the page itself, not just the part inside the provider: gives `<html>` and `<body>` the `--sunset-background` colour and no background image, over the app's own colour and gradients, and sets `<html>`'s `color-scheme` to the theme, so overscroll, short pages and the browser's own scrollbars match. Use it when Sunset owns the whole page; the previous values come back when the provider unmounts. |
| `children` | `ReactNode` | — | The part of your app that uses Sunset, usually all of it. It renders inside the `.sunset-root` element that scopes Sunset's styles and theme, and Sunset's dialogs, menus and toasts portal into a container there. |
| `contrast?` | `SunsetContrast` | — | How strong boundaries are. `"default"` keeps the light look: field outlines (Input, Select, Textarea, InputGroup, Combobox) and icon-only and grouped secondary Buttons are drawn below 3:1, and are told apart by their labels, fill and focus ring. `"aa"` draws every boundary at 3:1 or more (WCAG 2.2 AA, 1.4.11): choose it for public, regulated or accessibility-audited products. Overlays follow it. Default: the enclosing provider's, or `"default"`. |
| `navigate?` | `(href: string) => void` | — | Your router's navigate function, e.g. Next.js's `router.push` or React Router's `navigate`. Every link Sunset renders (Button with `href`, BreadcrumbLink, PaginationLink, Item and Marker with `href`, a SidebarMenuButton's `<a>`, …) then calls it on a plain left click instead of loading the page. Cmd/Ctrl-click, middle click and `target="_blank"` keep the browser's behaviour. It receives the `href` as written. A nested provider without one inherits its parent's. Default: none (links load pages normally). |
| `resolveHref?` | `(href: string) => string` | `none` | Turns a link's `href` into the one rendered in the page, e.g. adding a base path. `navigate` still receives the original `href`. |
| `storageKey?` | `string` | — | Remembers the theme a ThemeToggle sets, in `localStorage` under this key, and applies it before the first paint on the next visit. Default: none (the theme is not saved). |
| `theme?` | `SunsetTheme` | — | "light" (default) \| "dark" pin the theme; "system" follows prefers-color-scheme live. With `storageKey`, the theme used until the user has chosen one. |

#### ResolvedSunsetTheme

```ts
"dark" | "light"
```

#### SunsetContrast

`default`: the light look (field and icon-button outlines below 3:1). `aa`: every boundary at least 3:1 (WCAG 1.4.11).

```ts
"aa" | "default"
```

#### SunsetTheme

```ts
"dark" | "light" | "system"
```

#### useSetSunsetTheme

Sets the resolved theme from inside a SunsetProvider, and saves it when the provider has a `storageKey`. For ThemeToggle; `null` outside a provider.

```ts
() => ((theme: SunsetTheme) => void) | null
```

#### useSunsetOverlayPortal

The same, for an overlay that renders while closed (Select, Tooltip, DropdownMenu): the missing-provider error waits until the overlay opens, so a closed one renders anywhere, e.g. in an app's own unit tests (CODISOC G12). Returns the container and a ref for the overlay's content element, merged with the caller's own `ref`; the check runs when that element mounts.

```ts
<T extends HTMLElement>(componentName: string, ref: Ref<T> | undefined) => [HTMLElement | null, (instance: T | null) => void | (() => VoidOrUndefinedOnly)]
```

#### useSunsetPortalContainer

Portal container for the calling component — must be called from inside <SunsetProvider>. In development, rendering outside the provider throws with a message naming the component. In production it instead logs one warning and falls back to a lazily-created, light-themed container appended to document.body, so a consumer's missing provider degrades rather than crashes the app (decision 5).

```ts
(componentName: string) => HTMLElement | null
```

#### useSunsetTheme

The resolved (never "system") theme — used by Toaster instead of next-themes.

```ts
() => ResolvedSunsetTheme
```

#### useSunsetThemeIfPresent

Same resolved theme, but `null` when called outside a SunsetProvider — unlike useSunsetTheme(), which can't distinguish "no provider" from "a provider resolved to light". For components that need to know whether a SunsetProvider exists at all before deciding how to detect theme themselves (e.g. components/ai/thinking-orb, which is vendored and must still work standalone with its own ancestor/OS-preference detection when there's no SunsetProvider).

```ts
() => ResolvedSunsetTheme | null
```

## Contrast

`contrast` sets how strong boundaries are, for everything inside the provider and its overlays. `"default"` is the light look: the outlines of fields (Input, Select, Textarea, InputGroup, Combobox, DatePicker), of icon-only secondary Buttons and of ButtonGroups are drawn below 3:1, and a field is told apart by its label, fill and focus ring. `"aa"` draws every boundary at 3:1 or more, which WCAG 2.2 AA asks of a control's outline (1.4.11). It also darkens text on the brand blue (a primary Button, a selected day) and blue text (links, outline Buttons) to 4.5:1 or more; the blue itself stays. In `"default"`, white on the blue is 3:1. Choose `aa` for public, regulated or accessibility-audited products. A nested provider takes its parent's contrast unless it sets its own. Labelled secondary Buttons, Checkbox and Radio keep the strong outline in both.

```tsx
"use client"

import { DotsThreeIcon } from "@phosphor-icons/react/ssr"
import { Button, ButtonGroup, Input, Select, SelectContent, SelectItem, SelectTrigger, SelectValue, Stack, SunsetProvider, useSunsetTheme, type SunsetContrast } from "@coditas-ai/sunset-ui"

function Controls({ contrast }: { contrast: SunsetContrast }) {
  // A nested provider starts in light; follow the page's theme so dark mode shows dark controls.
  const theme = useSunsetTheme()
  return (
    <SunsetProvider theme={theme} contrast={contrast} background={false}>
      <Stack gap={3}>
        <strong>contrast=&quot;{contrast}&quot;</strong>
        <Input aria-label={`Name (${contrast})`} placeholder="Name" />
        <Select defaultValue="weekly">
          <SelectTrigger aria-label={`Frequency (${contrast})`}>
            <SelectValue />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="daily">Daily</SelectItem>
            <SelectItem value="weekly">Weekly</SelectItem>
          </SelectContent>
        </Select>
        <Stack direction="row" gap={2} align="center">
          <ButtonGroup>
            <Button variant="secondary">Day</Button>
            <Button variant="secondary">Week</Button>
          </ButtonGroup>
          <Button variant="secondary" square aria-label="More">
            <DotsThreeIcon />
          </Button>
        </Stack>
      </Stack>
    </SunsetProvider>
  )
}

export default function SunsetProviderContrast() {
  return (
    <Stack direction="row" gap={8}>
      <Controls contrast="default" />
      <Controls contrast="aa" />
    </Stack>
  )
}
```
