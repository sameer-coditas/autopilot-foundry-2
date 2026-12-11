---
name: components/button.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/button.md.

# Button

A clickable action, as a button or a link, in five styles and four sizes.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Button, ButtonProps } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `button` (or a link, with `href`).
- **Keyboard:** Tab reaches it; Enter or Space activates it.
- **Notes:** An icon-only one needs `aria-label`. `loading` keeps the name and sets `aria-busy`.

## Variants

Five visual styles, from the filled primary action to a text link.

```tsx
import { Button, Stack } from "@coditas-ai/sunset-ui"

export default function ButtonVariants() {
  return (
    <Stack direction="row" justify="center" wrap gap={3}>
      <Button>Primary</Button>
      <Button variant="secondary">Secondary</Button>
      <Button variant="ghost">Ghost</Button>
      <Button variant="destructive">Destructive</Button>
      <Button variant="link">Link</Button>
    </Stack>
  )
}
```

#### Button

| Prop | Type | Default | Description |
|---|---|---|---|
| `fullWidth?` | `boolean` | — | Stretch to fill the width of its container. |
| `href?` | `string` | — | Render an `<a>` instead of a `<button>`, e.g. for a Button used as a link. |
| `loading?` | `boolean` | `false` | Shows a spinner in place of the label and ignores clicks. The button keeps its width, so nothing around it moves. |
| `noHover?` | `boolean` | — | Suppress hover feedback entirely — for controls that shouldn't visually react on hover. |
| `pressed?` | `boolean` | — | For a button that toggles something on and off (a filter, Bold): `true` shows it pressed (a light primary tint) and sets `aria-pressed`; `false` sets `aria-pressed="false"`. Leave it out for an ordinary button (PMS2-G009). |
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height, padding and text size: `xsmall` is 24px tall (with `square`, a 24px icon button), `small` 28px, `compact` 32px, `medium` 40px, `comfortable` 48px, `large` 56px (icons scale with it). |
| `square?` | `boolean` | — | Equal width/height for that size, no horizontal padding — an icon-only button. |
| `target?` | `string` | — | Where to open the link (e.g. `"_blank"`). Only meaningful together with `href`. |
| `trailing?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | At the end of the button, after the label: a count, a shortcut, a chevron. The label then starts at the left and this sits at the right: with `fullWidth`, a menu-like row. |
| `unavailable?` | `boolean` | `false` | Looks unavailable (faded, `aria-disabled`) but still takes clicks and focus: for an action that explains on click why it can't run yet ("Add a source first"). Use `disabled` when it should do nothing. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"default"` | Visual style. `default` is the filled primary button; `secondary` is lower-emphasis (white, with an outline); `primary-outline` is a primary-blue outline with no fill; `ghost` has no background until hovered; `destructive` is tinted for dangerous actions and `outline-destructive` is a red outline with no fill; `link` looks like an underlined text link, `link-muted` the same in the muted text colour and `link-destructive` in red. |
| `wrap?` | `boolean` | `false` | Lets a long label take more lines (the button grows) instead of staying on one. |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Sizes

Extra small (24px, for dense icon buttons), small (28px), compact (32px), medium (40px), comfortable (48px) and large (56px). Icons scale with the size.

```tsx
import { ArrowRightIcon } from "@phosphor-icons/react/ssr"
import { Button, Stack } from "@coditas-ai/sunset-ui"

export default function ButtonSizes() {
  return (
    <Stack direction="row" align="center" justify="center" wrap gap={3}>
      <Button size="xsmall">
        Extra small <ArrowRightIcon />
      </Button>
      <Button size="small">
        Small <ArrowRightIcon />
      </Button>
      <Button size="compact">
        Compact <ArrowRightIcon />
      </Button>
      <Button size="medium">
        Medium <ArrowRightIcon />
      </Button>
      <Button size="comfortable">
        Comfortable <ArrowRightIcon />
      </Button>
      <Button size="large">
        Large <ArrowRightIcon />
      </Button>
    </Stack>
  )
}
```

## Layout props

`square` for icon-only buttons (with `size="xsmall"`, a 24px square), `fullWidth` to fill the container, and `noHover` to turn off hover feedback.

```tsx
import { PlusIcon, TrashIcon } from "@phosphor-icons/react/ssr"
import { Button, Stack } from "@coditas-ai/sunset-ui"

export default function ButtonLayout() {
  return (
    <Stack gap={4}>
      <Stack direction="row" gap={3}>
        <Button square aria-label="Add">
          <PlusIcon />
        </Button>
        <Button square variant="secondary" aria-label="Delete">
          <TrashIcon weight="duotone" />
        </Button>
        <Button square size="xsmall" variant="ghost" aria-label="Add, extra small">
          <PlusIcon />
        </Button>
        <Button variant="ghost" noHover>
          No hover feedback
        </Button>
      </Stack>
      <Button fullWidth>Fills its container</Button>
    </Stack>
  )
}
```

## As a link

With `href`, the button renders an `<a>`, with `target` and `rel` passed through.

```tsx
import { ArrowSquareOutIcon } from "@phosphor-icons/react/ssr"
import { Button, Stack } from "@coditas-ai/sunset-ui"

export default function ButtonLink() {
  return (
    <Stack direction="row" gap={3}>
      <Button href="#link">Go to a page</Button>
      <Button href="https://github.com/coditas-ai" target="_blank" rel="noreferrer" variant="secondary">
        Open in a new tab <ArrowSquareOutIcon />
      </Button>
    </Stack>
  )
}
```

## Muted links, unavailable, wrapping and rows

`variant="link-muted"` and `"link-destructive"` are links in the muted text colour and in red. `unavailable` fades the button and sets `aria-disabled` but keeps it clickable and focusable, for an action that explains why it can't run yet; `disabled` does nothing. `wrap` lets a long label take more lines. `trailing` puts a count, a shortcut or a chevron at the end, with the label at the start: with `fullWidth`, a menu-like row.

```tsx
import { CaretRightIcon, FolderIcon } from "@phosphor-icons/react/ssr"
import { Button, Stack } from "@coditas-ai/sunset-ui"

export default function ButtonStates() {
  return (
    <Stack gap={3}>
      <Stack direction="row" align="center" wrap gap={3}>
        <Button variant="link-muted">Skip for now</Button>
        <Button variant="link-destructive">Delete draft</Button>
        <Button unavailable title="Add a source first">Publish</Button>
      </Stack>
      <Button variant="secondary" wrap fullWidth>Export every section of the report as a PDF</Button>
      <Button variant="ghost" fullWidth trailing={<>12 <CaretRightIcon /></>}>
        <FolderIcon /> Drafts
      </Button>
    </Stack>
  )
}
```

## Loading

`loading` swaps the label for a spinner and ignores clicks. The button keeps its width, so nothing around it moves.

```tsx
import { Button, Stack } from "@coditas-ai/sunset-ui"

export default function ButtonLoading() {
  return (
    <Stack direction="row" wrap gap={3}>
      <Button loading>Save changes</Button>
      <Button loading variant="secondary">Save changes</Button>
      <Button loading variant="destructive" size="small">Delete</Button>
    </Stack>
  )
}
```

#### ButtonProps

```ts
Omit<Sealed<DetailedHTMLProps<ButtonHTMLAttributes<HTMLButtonElement>, HTMLButtonElement>>, "ref"> & ButtonOwnProps & { ref?: Ref<HTMLButtonElement | HTMLAnchorElement> | undefined; }
```

## With a tooltip

Put a Button (or a ToggleGroupItem) inside a TooltipTrigger; the trigger merges onto it. Give an icon-only button an `aria-label` too.

```tsx
import { PlusIcon, TextBIcon } from "@phosphor-icons/react/ssr"
import { Button, Tooltip, TooltipContent, TooltipTrigger, ToggleGroup, ToggleGroupItem, Stack } from "@coditas-ai/sunset-ui"

export default function ButtonTooltip() {
  return (
    <Stack direction="row" align="center" gap={4}>
      <Tooltip>
        <TooltipTrigger>
          <Button variant="secondary" square aria-label="Add to library">
            <PlusIcon />
          </Button>
        </TooltipTrigger>
        <TooltipContent>Add to library</TooltipContent>
      </Tooltip>
      <ToggleGroup type="multiple" aria-label="Formatting">
        <Tooltip>
          <TooltipTrigger>
            <ToggleGroupItem value="bold" aria-label="Bold">
              <TextBIcon />
            </ToggleGroupItem>
          </TooltipTrigger>
          <TooltipContent>Bold</TooltipContent>
        </Tooltip>
      </ToggleGroup>
    </Stack>
  )
}
```

## Outline variants and pressed

`primary-outline` is a primary-blue outline with no fill, beside a filled primary; `outline-destructive` a red outline for a dangerous action that shouldn't shout. `pressed` shows a toggle button pressed (a light primary tint) and sets `aria-pressed`.

```tsx
"use client"

import * as React from "react"
import { Button, Stack } from "@coditas-ai/sunset-ui"

export default function ButtonOutline() {
  const [bold, setBold] = React.useState(true)
  return (
    <Stack direction="row" justify="center" wrap gap={2}>
      <Button variant="primary-outline">Export</Button>
      <Button variant="outline-destructive">Remove vendor</Button>
      <Button variant="secondary" pressed={bold} onClick={() => setBold(!bold)}>
        Bold
      </Button>
    </Stack>
  )
}
```
