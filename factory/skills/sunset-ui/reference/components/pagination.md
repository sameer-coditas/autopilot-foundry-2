---
name: components/pagination.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/pagination.md.

# Pagination

Links to the pages of a long list.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Pagination, PaginationContent, PaginationEllipsis, PaginationItem, PaginationLink, PaginationNext, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `nav` named "pagination"; the current page has `aria-current="page"`.
- **Keyboard:** Tab moves through the page links; Enter follows.

## Default

Previous, next, page numbers and an ellipsis.

```tsx
import { Pagination, PaginationContent, PaginationEllipsis, PaginationItem, PaginationLink, PaginationNext, PaginationPrevious } from "@coditas-ai/sunset-ui"

export default function PaginationDefault() {
  return (
    <Pagination>
      <PaginationContent>
        <PaginationItem><PaginationPrevious href="#p1" /></PaginationItem>
        <PaginationItem><PaginationLink href="#p1">1</PaginationLink></PaginationItem>
        <PaginationItem><PaginationLink href="#p2" isActive>2</PaginationLink></PaginationItem>
        <PaginationItem><PaginationLink href="#p3">3</PaginationLink></PaginationItem>
        <PaginationItem><PaginationEllipsis /></PaginationItem>
        <PaginationItem><PaginationNext href="#p3" /></PaginationItem>
      </PaginationContent>
    </Pagination>
  )
}
```

#### Pagination

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PaginationContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PaginationEllipsis

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PaginationItem

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 279 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PaginationLink

| Prop | Type | Default | Description |
|---|---|---|---|
| `disabled?` | `boolean` | — | Without `href` the link is a button (put the action in `onClick`). A disabled one can't be pressed and looks dimmed. |
| `isActive?` | `boolean` | — | Mark this as the current page: outlined instead of ghost, and `aria-current="page"` for screen readers. |
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height, padding and text size: `xsmall` is 24px tall (with `square`, a 24px icon button), `small` 28px, `compact` 32px, `medium` 40px, `comfortable` 48px, `large` 56px (icons scale with it). |
| … | | | Plus 286 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PaginationNext

| Prop | Type | Default | Description |
|---|---|---|---|
| `disabled?` | `boolean` | — | Without `href` the link is a button (put the action in `onClick`). A disabled one can't be pressed and looks dimmed. |
| `isActive?` | `boolean` | — | Mark this as the current page: outlined instead of ghost, and `aria-current="page"` for screen readers. |
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height, padding and text size: `xsmall` is 24px tall (with `square`, a 24px icon button), `small` 28px, `compact` 32px, `medium` 40px, `comfortable` 48px, `large` 56px (icons scale with it). |
| `text?` | `string` | — | Visible label beside the chevron, shown from the `sm` breakpoint up (only the chevron below it). Default: `"Next"`. The accessible name stays "Go to next page"; pass `aria-label` too when translating. |
| … | | | Plus 286 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### PaginationPrevious

| Prop | Type | Default | Description |
|---|---|---|---|
| `disabled?` | `boolean` | — | Without `href` the link is a button (put the action in `onClick`). A disabled one can't be pressed and looks dimmed. |
| `isActive?` | `boolean` | — | Mark this as the current page: outlined instead of ghost, and `aria-current="page"` for screen readers. |
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height, padding and text size: `xsmall` is 24px tall (with `square`, a 24px icon button), `small` 28px, `compact` 32px, `medium` 40px, `comfortable` 48px, `large` 56px (icons scale with it). |
| `text?` | `string` | — | Visible label beside the chevron, shown from the `sm` breakpoint up (only the chevron below it). Default: `"Previous"`. The accessible name stays "Go to previous page"; pass `aria-label` too when translating. |
| … | | | Plus 286 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Buttons

Without `href` a PaginationLink, PaginationPrevious or PaginationNext is a button: put the action in `onClick`, and `disabled` dims it and stops presses.

```tsx
"use client"

import { useState } from "react"
import { Pagination, PaginationContent, PaginationItem, PaginationNext, PaginationPrevious, PaginationLink } from "@coditas-ai/sunset-ui"

export default function PaginationButtons() {
  const [page, setPage] = useState(1)
  return (
    <Pagination>
      <PaginationContent>
        <PaginationItem><PaginationPrevious disabled={page === 1} onClick={() => setPage(page - 1)} /></PaginationItem>
        <PaginationItem><PaginationLink isActive>{page}</PaginationLink></PaginationItem>
        <PaginationItem><PaginationNext disabled={page === 3} onClick={() => setPage(page + 1)} /></PaginationItem>
      </PaginationContent>
    </Pagination>
  )
}
```
