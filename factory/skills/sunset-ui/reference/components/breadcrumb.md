---
name: components/breadcrumb.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/breadcrumb.md.

# Breadcrumb

Shows where the current page sits in the site's hierarchy.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Breadcrumb, BreadcrumbEllipsis, BreadcrumbItem, BreadcrumbLink, BreadcrumbList, BreadcrumbPage, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `nav` named "breadcrumb" with an ordered list; the current page has `aria-current="page"`.
- **Keyboard:** Tab moves through the links.

## Default

Long trails can collapse into an ellipsis.

```tsx
import { Breadcrumb, BreadcrumbEllipsis, BreadcrumbItem, BreadcrumbLink, BreadcrumbList, BreadcrumbPage, BreadcrumbSeparator } from "@coditas-ai/sunset-ui"

export default function BreadcrumbDefault() {
  return (
    <Breadcrumb>
      <BreadcrumbList>
        <BreadcrumbItem>
          <BreadcrumbLink href="#home">Home</BreadcrumbLink>
        </BreadcrumbItem>
        <BreadcrumbSeparator />
        <BreadcrumbItem>
          <BreadcrumbEllipsis />
        </BreadcrumbItem>
        <BreadcrumbSeparator />
        <BreadcrumbItem>
          <BreadcrumbLink href="#components">Components</BreadcrumbLink>
        </BreadcrumbItem>
        <BreadcrumbSeparator />
        <BreadcrumbItem>
          <BreadcrumbPage>Breadcrumb</BreadcrumbPage>
        </BreadcrumbItem>
      </BreadcrumbList>
    </Breadcrumb>
  )
}
```

#### Breadcrumb

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BreadcrumbEllipsis

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BreadcrumbItem

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 279 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BreadcrumbLink

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 286 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BreadcrumbList

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 281 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BreadcrumbPage

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### BreadcrumbSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 279 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
