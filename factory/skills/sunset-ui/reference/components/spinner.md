---
name: components/spinner.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/spinner.md.

# Spinner

An indeterminate loading indicator.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Spinner } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `status`, named "Loading" (or its `aria-label`); with `label`, the status reads that text.
- **Keyboard:** None.

## Default

For waits of unknown length.

```tsx
import { Button, Spinner, Stack } from "@coditas-ai/sunset-ui"

export default function SpinnerDefault() {
  return (
    <Stack direction="row" align="center" gap={4}>
      <Spinner />
      <Button disabled>
        <Spinner /> Saving
      </Button>
    </Stack>
  )
}
```

#### Spinner

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Text shown beside the spinner, such as "Saving…". Without it, screen readers hear "Loading". |
| `size?` | `"lg" \| "md" \| "sm"` | `"sm"` | `sm` 16px, `md` 24px, `lg` 32px. |
| … | | | Plus 486 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Sizes and a label

`size` is `sm` (16px), `md` (24px) or `lg` (32px). `label` shows text beside it, such as "Saving…", and is what screen readers hear.

```tsx
import { Spinner, Stack } from "@coditas-ai/sunset-ui"

export default function SpinnerSizes() {
  return (
    <Stack direction="row" align="center" justify="center" gap={6}>
      <Spinner size="sm" />
      <Spinner size="md" />
      <Spinner size="lg" />
      <Spinner label="Saving…" />
    </Stack>
  )
}
```
