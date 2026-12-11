---
name: components/illustration.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/illustration.md.

# Illustration

Six spot illustrations for empty and end states, drawn in the theme's colours.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Illustration } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Hidden from screen readers unless `label` names it; then `img`.
- **Keyboard:** None.
- **Notes:** The empty state's title and description say what happened; the illustration adds nothing a screen reader needs.

## Default

`no-data`, `no-results`, `error`, `offline`, `first-run` and `done`. Each is drawn only in Sunset's colour tokens (the card, the muted surface, the strong border and one accent: the primary, or the status colour the moment calls for), so it follows every theme and both modes. Put one in an `EmptyMedia` above the title, one per screen. Decorative unless you pass `label`.

```tsx
import { Grid, GridItem, Illustration, Stack, Text } from "@coditas-ai/sunset-ui"

const NAMES = ["no-data", "no-results", "error", "offline", "first-run", "done"] as const

export default function IllustrationDefault() {
  return (
    <Grid columns={3}>
      {NAMES.map((name) => (
        <GridItem key={name}>
          <Stack align="center" gap={1}>
            <Illustration name={name} />
            <Text size="xs" tone="muted">{name}</Text>
          </Stack>
        </GridItem>
      ))}
    </Grid>
  )
}
```

#### Illustration

A spot illustration for an empty or end state: `no-data`, `no-results`, `error`, `offline`, `first-run` or `done`. It follows the theme and mode it sits in. Put it in an `EmptyMedia`, above the title; one per screen.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | — | Its accessible name, when it says something the text beside it doesn't. Without one it's decorative. |
| `name` | `"done" \| "error" \| "first-run" \| "no-data" \| "no-results" \| "offline"` | — | Which moment it pictures. |
| `size?` | `"md" \| "sm"` | — | `"sm"` (120 × 90) or `"md"` (160 × 120, the default). |

## In an empty state

`size="sm"` (120 × 90) for an empty state inside a card; `md` (160 × 120, the default) for a page.

```tsx
import { Button, Card, CardContent, Empty, EmptyContent, EmptyDescription, EmptyHeader, EmptyMedia, EmptyTitle, Illustration } from "@coditas-ai/sunset-ui"

export default function IllustrationInEmpty() {
  return (
    <Card>
      <CardContent>
        <Empty>
          <EmptyHeader>
            <EmptyMedia><Illustration name="no-results" size="sm" /></EmptyMedia>
            <EmptyTitle>No invoices match</EmptyTitle>
            <EmptyDescription>Try another date range, or clear the filters.</EmptyDescription>
          </EmptyHeader>
          <EmptyContent>
            <Button variant="secondary">Clear filters</Button>
          </EmptyContent>
        </Empty>
      </CardContent>
    </Card>
  )
}
```
