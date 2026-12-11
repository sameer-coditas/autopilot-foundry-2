---
name: components/grid.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/grid.md.

# Grid

A 12-column grid; each GridItem covers some of the columns.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Grid, GridItem, GridSpan } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content (no interactive role).
- **Keyboard:** None: nothing to operate.

## Default

`span` is the number of columns (1 to 12) a GridItem covers.

```tsx
import { Card, CardContent, Grid, GridItem } from "@coditas-ai/sunset-ui"

export default function GridDefault() {
  return (
    <Grid>
      <GridItem span={12}>
        <Card><CardContent>span 12</CardContent></Card>
      </GridItem>
      <GridItem span={8}>
        <Card><CardContent>span 8</CardContent></Card>
      </GridItem>
      <GridItem span={4}>
        <Card><CardContent>span 4</CardContent></Card>
      </GridItem>
    </Grid>
  )
}
```

#### Grid

| Prop | Type | Default | Description |
|---|---|---|---|
| `columns?` | `1 \| 5 \| 2 \| 4 \| 3 \| 6 \| 12` | `12` | Equal columns: 1 to 6, or 12. `GridItem` spans count these columns. |
| `gap?` | `SunsetSpace` | — | Space between the cells, a step of the spacing scale (`--sunset-space-*`). Default: the grid gap token (`--sunset-grid-gap`). |
| `rail?` | `"end" \| "start"` | `none` | A fixed-width side rail beside a column that takes the rest: `start` makes the first child the rail, `end` the last. `columns` and GridItem spans don't apply then. Below `md` (48rem) the two stack. |
| `railWidth?` | `"lg" \| "md" \| "sm"` | `"md"` | The rail's width: `sm` 240px, `md` 280px, `lg` 320px. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### GridItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `scrollbar?` | `"auto" \| "hidden"` | `"auto"` | `hidden` hides the scrollbar of a sticky item that scrolls; it still scrolls. |
| `span?` | `GridSpan` | `12` | Columns covered, 1 to 12. |
| `spanLg?` | `GridSpan` | — | Columns covered from the `lg` breakpoint (64rem) up. Default: same as `spanMd`, or `span`. |
| `spanMd?` | `GridSpan` | — | Columns covered from the `md` breakpoint (48rem) up. Default: same as `span`. |
| `sticky?` | `boolean` | `false` | Sticks below the TopBar while the page scrolls (an options panel beside a long form), at most the screen's height, scrolling inside when taller. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### GridSpan

How many of the 12 columns a GridItem covers.

```ts
1 | 5 | 2 | 4 | 3 | 6 | 12 | 8 | 7 | 9 | 10 | 11
```

## Responsive

`spanMd` and `spanLg` change the span from 48rem and 64rem of the browser window up.

```tsx
import { Card, CardContent, Grid, GridItem } from "@coditas-ai/sunset-ui"

export default function GridResponsive() {
  return (
    <Grid gap={4}>
      <GridItem span={12} spanMd={6} spanLg={4}>
        <Card><CardContent>12, then 6, then 4</CardContent></Card>
      </GridItem>
      <GridItem span={12} spanMd={6} spanLg={4}>
        <Card><CardContent>12, then 6, then 4</CardContent></Card>
      </GridItem>
      <GridItem span={12} spanMd={12} spanLg={4}>
        <Card><CardContent>12, then 12, then 4</CardContent></Card>
      </GridItem>
    </Grid>
  )
}
```

## Side rail and sticky

`rail="start"` (or `"end"`) makes the first (or last) child a fixed-width rail and gives the other the rest: `railWidth` is `sm` 240px, `md` 280px or `lg` 320px. Below 48rem they stack. `sticky` on a GridItem keeps it below the TopBar while the page scrolls, at most the screen's height, scrolling inside; `scrollbar="hidden"` hides its scrollbar.

```tsx
import { Card, CardContent, CardHeader, CardTitle, Grid, GridItem, Stack } from "@coditas-ai/sunset-ui"

export default function GridRail() {
  return (
    <Stack gap={4}>
      <Grid rail="start" railWidth="sm">
        <Card size="sm">
          <CardHeader>
            <CardTitle>Filters</CardTitle>
          </CardHeader>
          <CardContent>A 240px rail; the results take the rest.</CardContent>
        </Card>
        <Card size="sm">
          <CardHeader>
            <CardTitle>Results</CardTitle>
          </CardHeader>
          <CardContent>Below 48rem the rail stacks above the results.</CardContent>
        </Card>
      </Grid>
      <Grid>
        <GridItem span={8}>
          <Card size="sm">
            <CardContent>A long form. On a real page, the panel at the right stays below the TopBar as the form scrolls.</CardContent>
          </Card>
        </GridItem>
        <GridItem span={4} sticky scrollbar="hidden">
          <Card size="sm">
            <CardHeader>
              <CardTitle>Options</CardTitle>
            </CardHeader>
            <CardContent>`sticky` on GridItem.</CardContent>
          </Card>
        </GridItem>
      </Grid>
    </Stack>
  )
}
```

## Columns

`columns` sets equal columns (1 to 6, or 12): five equal columns here. GridItem `span` counts these columns.

```tsx
import { Grid, GridItem } from "@coditas-ai/sunset-ui"

const cell = { padding: "var(--sunset-space-3)", border: "1px solid var(--sunset-border)", borderRadius: "0.5rem", textAlign: "center", fontSize: "0.875rem" } as const

export default function GridColumns() {
  return (
    <Grid columns={5} gap={3}>
    <GridItem span={1}><div style={cell}>1</div></GridItem>
    <GridItem span={1}><div style={cell}>2</div></GridItem>
    <GridItem span={1}><div style={cell}>3</div></GridItem>
    <GridItem span={1}><div style={cell}>4</div></GridItem>
    <GridItem span={1}><div style={cell}>5</div></GridItem>
  </Grid>
  )
}
```
