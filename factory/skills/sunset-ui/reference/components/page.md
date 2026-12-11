---
name: components/page.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/page.md.

# Page

The page column and the sections inside it: the blocks of a page, 12px apart.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Page, Section } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content (no interactive role).
- **Keyboard:** None: nothing to operate.

## Default

A Page holds Sections; a Section holds a Grid.

```tsx
import { Card, CardContent, CardHeader, CardTitle, Grid, GridItem, Page, Section } from "@coditas-ai/sunset-ui"

export default function PageDefault() {
  return (
    <Page>
      <Section>
        <Grid>
          <GridItem span={12} spanMd={6}>
            <Card>
              <CardHeader><CardTitle>Overview</CardTitle></CardHeader>
              <CardContent>Cards are surfaces on the page.</CardContent>
            </Card>
          </GridItem>
          <GridItem span={12} spanMd={6}>
            <Card>
              <CardHeader><CardTitle>Activity</CardTitle></CardHeader>
              <CardContent>The page is the canvas.</CardContent>
            </Card>
          </GridItem>
        </Grid>
      </Section>
    </Page>
  )
}
```

#### Page

| Prop | Type | Default | Description |
|---|---|---|---|
| `padded?` | `boolean` | `false` | 24px padding on every side, for a page outside a SidebarInset (which pads its own). |
| `width?` | `"full" \| "narrow" \| "prose" \| "wide"` | `"full"` | The widest it gets, centred: `wide` 80rem, `narrow` 48rem, `prose` about 65 characters (a reading page). |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### Section

| Prop | Type | Default | Description |
|---|---|---|---|
| `action?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A button or link at the right of the title, such as "View all". |
| `title?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A small heading over the block (an `h2`), for a block that isn't one card: a list of cards, a table and its filters. |
| `width?` | `"full" \| "narrow" \| "prose" \| "wide"` | `"full"` | The widest it gets, centred, as for Page: `wide`, `narrow` or `prose`. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Section title

`title` on Section is a small heading (an h2) over a block that isn't one card, such as a list of cards or a table and its filters; `action` sits at its right, such as a View all link. `width` on Page or Section stops it at a width, centred: `wide` (80rem), `narrow` (48rem) or `prose` (about 65 characters, for a reading page); `padded` on Page adds 24px all round, for a page outside a SidebarInset.

```tsx
import { Button, Card, CardContent, Page, Section } from "@coditas-ai/sunset-ui"

export default function PageSection() {
  return (
    <Page>
      <Section title="Recent runs" action={<Button variant="ghost" size="small">View all</Button>}>
        <Card>
          <CardContent>Run 1842 finished in 4m 12s.</CardContent>
        </Card>
      </Section>
    </Page>
  )
}
```
