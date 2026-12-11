---
name: components/page-header.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/page-header.md.

# PageHeader

The header of a page: a title, a description and actions, on a frosted card.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { PageHeader } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** The page's `h1`, with its back link and actions.
- **Keyboard:** Tab moves through the back link and actions.

## Default

`title` is the page's h1. `actions` take the last 3 of 12 columns from `lg` up, at the bottom right (without them the title takes all 12), and drop under the title below `lg`.

```tsx
import { Button, PageHeader } from "@coditas-ai/sunset-ui"

export default function PageHeaderDefault() {
  return (
    <PageHeader
      title="Accounts"
      description="Every company you sell to, with its owner and the last time you spoke."
      actions={
        <>
          <Button variant="secondary">Import</Button>
          <Button>New account</Button>
        </>
      }
    />
  )
}
```

#### PageHeader

The header of a page: its title, a description and the page's actions, on a frosted card. Put it right after the `TopBar` and the two read as one card. `children` is a row under the header, such as KPI tiles.

| Prop | Type | Default | Description |
|---|---|---|---|
| `actions?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Buttons on the right (the last 3 of 12 columns, from `lg` up). They sit at the bottom right and wrap; below `lg` they drop under the title. |
| `back?` | `{ href?: string \| undefined; onClick?: (() => void) \| undefined; label?: string \| undefined; }` | `none` | A back arrow before the title, for a detail page opened from a list: `{ href }` makes it a link, `{ onClick }` a button. `label` is its accessible name. |
| `badge?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A Badge (or two) beside the title, on its line. |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | A row under the header, 24px below it, such as KPI tiles. |
| `description?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | One or two lines under the title. |
| `eyebrow?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A small row above the title: a short status, the user's role, a count. |
| `meta?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A muted line under the description: owner, dates, IDs. |
| `title` | `ReactNode` | — | The page's title, rendered as its `h1`. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## A row under the header

`children` render in a row 24px under the header, such as KPI tiles. Put a PageHeader right after a TopBar and the two read as one card.

```tsx
import { Card, CardContent, CardDescription, CardHeader, CardTitle, Grid, GridItem, PageHeader } from "@coditas-ai/sunset-ui"

export default function PageHeaderRow() {
  return (
    <PageHeader title="Pipeline" description="Open deals by stage.">
      <Grid>
        {[
          ["Open", "$4.82M"],
          ["Committed", "$1.46M"],
          ["Won this month", "$212K"],
        ].map(([label, value]) => (
          <GridItem key={label} span={12} spanMd={4}>
            <Card size="sm">
              <CardHeader>
                <CardDescription>{label}</CardDescription>
                <CardTitle>{value}</CardTitle>
              </CardHeader>
            </Card>
          </GridItem>
        ))}
      </Grid>
    </PageHeader>
  )
}
```

## Back, eyebrow, badge and meta

`back` puts an arrow before the title (`{ href }` a link, `{ onClick }` a button; `label` names it, default "Back"). `eyebrow` is a small row above the title; `badge` sits beside the title; `meta` is a muted line under the description.

```tsx
import { Badge, Button, PageHeader } from "@coditas-ai/sunset-ui"

export default function PageHeaderBack() {
  return (
    <PageHeader
      back={{ href: "#vendors", label: "Back to vendors" }}
      eyebrow="Vendor · Tier 1"
      title="Acme Supplies"
      badge={<Badge variant="success" dot>Active</Badge>}
      description="Office furniture and fit-outs for the Pune and Bengaluru offices."
      meta="Owner: Priya Sharma · Since March 2024 · VND-0142"
      actions={<Button>Edit vendor</Button>}
    />
  )
}
```
