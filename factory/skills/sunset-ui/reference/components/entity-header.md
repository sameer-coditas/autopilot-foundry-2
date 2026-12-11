---
name: components/entity-header.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/entity-header.md.

# EntityHeader

The top of a page about one thing: a picture, a name, a line of detail, figures and actions.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { EntityHeader } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A heading for the entity, with its meta and actions.
- **Keyboard:** Tab moves through the actions.

## Default

Pass an `Avatar` as `media`, a `title`, a `meta` line, `stats` as label and value pairs, and `Button`s as `actions`. Every slot but `title` is optional.

```tsx
import { Avatar, AvatarFallback, Button, EntityHeader } from "@coditas-ai/sunset-ui"

export default function EntityHeaderDefault() {
  return (
    <EntityHeader
      media={
        <Avatar size="lg" shape="square">
          <AvatarFallback>AC</AvatarFallback>
        </Avatar>
      }
      title="Acme Corp"
      meta="Customer since 2024 · Pune"
      stats={[
        { label: "Plan", value: "Enterprise" },
        { label: "Seats", value: "240" },
        { label: "Renews", value: "1 Mar 2027" },
      ]}
      actions={
        <>
          <Button variant="secondary">Edit</Button>
          <Button>Contact</Button>
        </>
      }
    />
  )
}
```

#### EntityHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| `actions?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Buttons on the right, such as a `Button`: at the end of the breadcrumb row when there is a `breadcrumb`, otherwise beside the title. They drop to the next line when the row is too narrow. |
| `badge?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | A `Badge` next to the title, such as a status. |
| `breadcrumb?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | A row above everything else, such as a `Breadcrumb`. |
| `media?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | The picture: an `Avatar` or a logo. |
| `meta?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | One line under the title, such as a type, an owner or a date. |
| `stats?` | `{ label: ReactNode; value: ReactNode; hint?: ReactNode; }[]` | — | A row of figures under the title, each a `label` over a `value`, with an optional `hint` under the value. |
| `surface?` | `"dark" \| "default"` | `"default"` | `dark` is for a header on a dark surface (an inverted band or hero) in either theme: the title, meta and figures use the light text colours. It paints no background of its own, and the `badge` and `actions` you pass keep their own colours. |
| `title` | `ReactNode` | — | The entity's name, rendered as the page's `h1`. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Hero card

Pass a `Breadcrumb` as `breadcrumb` for a row above the title, and a `badge` next to it. With a breadcrumb, the `actions` sit at the right end of the breadcrumb row. Put the header inside a `Card` for one hero card: the breadcrumb, the title and the figures share one surface.

```tsx
import {
  Avatar,
  AvatarFallback,
  Badge,
  Breadcrumb,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
  Button,
  Card,
  CardContent,
  EntityHeader,
} from "@coditas-ai/sunset-ui"

export default function EntityHeaderHero() {
  return (
    <Card>
      <CardContent>
        <EntityHeader
          breadcrumb={
            <Breadcrumb>
              <BreadcrumbList>
                <BreadcrumbItem>
                  <BreadcrumbLink href="#">Companies</BreadcrumbLink>
                </BreadcrumbItem>
                <BreadcrumbSeparator />
                <BreadcrumbItem>
                  <BreadcrumbPage>Acme Corp</BreadcrumbPage>
                </BreadcrumbItem>
              </BreadcrumbList>
            </Breadcrumb>
          }
          media={
            <Avatar size="lg" shape="square">
              <AvatarFallback>AC</AvatarFallback>
            </Avatar>
          }
          title="Acme Corp"
          badge={<Badge variant="success">Active</Badge>}
          meta="Customer since 2024 · Pune"
          stats={[
            { label: "Plan", value: "Enterprise" },
            { label: "Seats", value: "240" },
            { label: "Renews", value: "1 Mar 2027" },
          ]}
          actions={
            <>
              <Button variant="secondary">Edit</Button>
              <Button>Contact</Button>
            </>
          }
        />
      </CardContent>
    </Card>
  )
}
```

## On a dark surface

`surface="dark"` is for a header on a dark band or hero, in either theme: the title, meta and figures switch to the light text colours. It paints no background; the `badge` and `actions` you pass keep their own colours.

```tsx
import { Avatar, AvatarFallback, Badge, Button, EntityHeader } from "@coditas-ai/sunset-ui"

export default function EntityHeaderDark() {
  return (
    <EntityHeader
      surface="dark"
      media={
        <Avatar size="lg" shape="square">
          <AvatarFallback>AC</AvatarFallback>
        </Avatar>
      }
      title="Acme Corp"
      badge={<Badge variant="success">Active</Badge>}
      meta="Customer since 2024 · Pune"
      stats={[
        { label: "Plan", value: "Enterprise" },
        { label: "Seats", value: "240" },
        { label: "Renews", value: "1 Mar 2027" },
      ]}
      actions={<Button>Contact</Button>}
    />
  )
}
```
