---
name: components/card.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/card.md.

# Card

A container for one topic: header, content and footer.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Card, CardAction, CardContent, CardDescription, CardFooter, CardHeader, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A region of content; CardTitle is a heading (`h3` by default, `level` to change). With `href`, the title is a link stretched over the card.
- **Keyboard:** None of its own; a card with `href` is one Tab stop, its title link (buttons inside are their own stops).
- **Notes:** Pick CardTitle's `level` to fit the page's outline. A truncated title shows in full on hover; its text stays whole for screen readers. A `floating` card is not a dialog: it doesn't take focus or trap it, and it stays in the Tab order where it is in the page.

## Default

An action can sit in the header's corner.

```tsx
import { Button, Card, CardAction, CardContent, CardDescription, CardFooter, CardHeader, CardTitle, Stack } from "@coditas-ai/sunset-ui"

export default function CardDefault() {
  return (
    <Stack direction="row" justify="center" wrap gap={4}>
      <div style={{ width: "18.75rem" }}>
        <Card>
          <CardHeader>
            <CardTitle>Team plan</CardTitle>
            <CardDescription>For up to 20 people.</CardDescription>
            <CardAction>
              <Button variant="ghost" size="small">Edit</Button>
            </CardAction>
          </CardHeader>
          <CardContent>Billed monthly. Cancel any time.</CardContent>
          <CardFooter>
            <Button fullWidth>Upgrade</Button>
          </CardFooter>
        </Card>
      </div>
      <div style={{ width: "15rem" }}>
        <Card size="sm">
          <CardHeader>
            <CardTitle>size=&quot;sm&quot;</CardTitle>
            <CardDescription>Tighter spacing.</CardDescription>
          </CardHeader>
        </Card>
      </div>
    </Stack>
  )
}
```

#### Card

| Prop | Type | Default | Description |
|---|---|---|---|
| `as?` | `"div" \| "form" \| "section"` | `"div"` | The element it renders: `section` for a region of a page, `form` for a card that is a form (it then takes `onSubmit`). |
| `attention?` | `boolean` | `false` | Draws a 2px brand ring round the card, to call attention to it (a step to finish, a new result). |
| `floating?` | `"bottom-right"` | `none` | `bottom-right` floats the card over the page, 24px from the screen's bottom-right corner, 340px wide (narrower on a small screen) and at most half the screen tall, scrolling inside when taller. For a panel that stays in view (issues, a chat). |
| `href?` | `string` | `none` | Makes the whole card a link: its CardTitle becomes the link (so the name read out is the title), stretched over the card, with a hover and a focus ring. Buttons and links inside the card still work on their own. |
| `size?` | `"default" \| "sm"` | `"default"` | `sm` tightens the card's spacing (16px instead of 24px) and shrinks the title text (16px instead of 24px). |
| `surface?` | `"deep" \| "default"` | `"default"` | `deep` is a card with its own surface: one step darker than a normal card in dark, one step tinted in light. Text, badges and buttons inside follow it with no extra styling, and cards nested inside keep the normal surface. |
| `target?` | `string` | — | Where the link opens (with `href`), e.g. `"_blank"`. |
| `tone?` | `"destructive" \| "info" \| "success" \| "warning"` | `none` | Tints the card's background and outline for a state: `success`, `warning`, `info` or `destructive`. |
| `variant?` | `"default" \| "outline"` | `"default"` | `outline` is a card with a 1px border and no fill, blur or shadow: for grouping content inside another card (a day in an activity feed, a set of settings). It takes the colours of what it sits on. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CardAction

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CardContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `collapse?` | `boolean` | `true` | `false` never caps the content. |
| `maxHeight?` | `number` | `480` | The height a table or a list of rows stops at, in px (a multiple of 4). Longer content is cut there, with a fade and a Show all button that opens it in place. Content other than a table or list is never capped. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CardDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CardFooter

| Prop | Type | Default | Description |
|---|---|---|---|
| `justify?` | `"between" \| "center" \| "end" \| "start"` | `"start"` | How the footer lines up its children: `between` puts the first at the start and the last at the end (an author and a Delete button). |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CardHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CardTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `chip?` | `boolean` | `false` | With `icon`: puts the icon in a 32px rounded chip on a muted background, for a card headed by text only. |
| `href?` | `string` | `none` | Makes the title a link, in the title's own font and colour (underlined on hover). On a Card with `href`, the card's link is used. |
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A 20px muted icon before the title, 8px from the text. Hidden from screen readers. |
| `level?` | `1 \| 5 \| 2 \| 4 \| 3 \| 6` | `3` | The heading level it renders (`h1`–`h6`), to fit the page's outline. The look stays the same. |
| `target?` | `string` | — | Where the link opens (with `href`), e.g. `"_blank"`. |
| `truncate?` | `boolean \| "fade"` | `false` | Keeps the title on one line. `true` ends a long title with "…"; `"fade"` fades out its last 48px. Either way the full title shows on hover (when it is text), and the header keeps 40px between the title and its CardAction. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Tone

`tone` tints the card for a state: success, warning, info or destructive.

```tsx
import { Card, CardDescription, CardHeader, CardTitle, Stack } from "@coditas-ai/sunset-ui"

const tones = ["success", "warning", "info", "destructive"] as const

export default function CardTone() {
  return (
    <Stack direction="row" justify="center" wrap gap={4}>
      {tones.map((tone) => (
        <div key={tone} style={{ width: "12.5rem" }}>
          <Card tone={tone}>
            <CardHeader>
              <CardTitle>{tone}</CardTitle>
              <CardDescription>tone=&quot;{tone}&quot;</CardDescription>
            </CardHeader>
          </Card>
        </div>
      ))}
    </Stack>
  )
}
```

## Surface

`surface="deep"` gives a card its own surface: one step darker than a normal card in dark, one step tinted in light. What sits inside follows it; cards nested inside keep the normal surface.

```tsx
import { BriefcaseIcon, UsersIcon } from "@phosphor-icons/react/ssr"
import { Badge, Button, Card, CardContent, PageHeader, StatCard, Stack } from "@coditas-ai/sunset-ui"

export default function CardSurface() {
  return (
    <Card surface="deep">
      <CardContent>
        <Stack gap={4}>
          <PageHeader
            title="Pipeline"
            description="Open deals by owner, with what moved this week."
            actions={
              <>
                <Badge variant="success">On track</Badge>
                <Button>New deal</Button>
              </>
            }
          />
          <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "var(--sunset-space-4)" }}>
            <StatCard icon={<BriefcaseIcon weight="duotone" />} value="$4.8M" label="Open pipeline" change={{ pct: 5, description: "Up 5% on last month." }} />
            <StatCard icon={<UsersIcon weight="duotone" />} value="38" label="Deals in progress" change={{ pct: -2, description: "Down 2% on last month." }} />
          </div>
        </Stack>
      </CardContent>
    </Card>
  )
}
```

## Outline

`variant="outline"` is a card with a 1px border and no fill, blur or shadow, for grouping content inside another card: a day in an activity feed, a set of settings. It shows what it sits on.

```tsx
import { ShoppingBagIcon, BriefcaseIcon } from "@phosphor-icons/react/ssr"
import { Card, CardContent, CardHeader, CardTitle, ItemGroup, ListRow } from "@coditas-ai/sunset-ui"

export default function CardOutline() {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Activity</CardTitle>
      </CardHeader>
      <CardContent>
        <Card variant="outline" size="sm">
          <CardContent>
            <ItemGroup label="Today · 30 Apr">
              <ListRow leadingChip leading={<BriefcaseIcon />} title="Acme Corp payroll" meta="Salary · 09:00" trailing="+$3,100.00" />
              <ListRow leadingChip leading={<ShoppingBagIcon />} title="Greenleaf Market" meta="Groceries · 18:40" trailing="−$86.40" />
            </ItemGroup>
          </CardContent>
        </Card>
      </CardContent>
    </Card>
  )
}
```

## Title icon and plain footer

`icon` on CardTitle adds a 20px muted icon 8px before the title; add `chip` to put it in a 32px rounded chip (for a card headed by text only). A card nested in a `size="sm"` card keeps its own title size. `plain` on CardFooter removes its tint and top border.

```tsx
import { FolderIcon } from "@phosphor-icons/react/ssr"
import { Button, Card, CardContent, CardFooter, CardHeader, CardTitle, Stack } from "@coditas-ai/sunset-ui"

export default function CardDetails() {
  return (
    <Stack direction="row" wrap gap={4}>
      <div style={{ width: "17.5rem" }}><Card>
        <CardHeader><CardTitle icon={<FolderIcon weight="duotone" />}>With an icon</CardTitle></CardHeader>
        <CardContent>The icon is 20px and muted. The footer has no tint or border.</CardContent>
        <CardFooter><Button variant="secondary" size="small">Footer</Button></CardFooter>
      </Card></div>
      <div style={{ width: "17.5rem" }}><Card>
        <CardHeader><CardTitle icon={<FolderIcon />} chip>With an icon chip</CardTitle></CardHeader>
        <CardContent>For a card headed by text alone: the icon sits in a 32px chip.</CardContent>
      </Card></div>
      <div style={{ width: "17.5rem" }}><Card size="sm">
        <CardHeader><CardTitle>Small card</CardTitle></CardHeader>
        <CardContent>
          <Card><CardHeader><CardTitle>Nested card keeps its own title size</CardTitle></CardHeader></Card>
        </CardContent>
      </Card></div>
    </Stack>
  )
}
```

## Cards in a row

In a `GridItem` or a row `Stack`, a Card fills the row's height: the tallest card sets it, the others stretch with their content at the top, and CardFooter sits at the bottom so actions line up. In a row `Stack` each card takes an equal share of the width (at least 240px; add `wrap` to wrap). Gaps between cards are 12px: never set your own.

```tsx
import { Button, Card, CardContent, CardDescription, CardFooter, CardHeader, CardTitle, Stack } from "@coditas-ai/sunset-ui"

export default function CardRow() {
  return (
    <Stack direction="row" wrap>
      <Card>
        <CardHeader>
          <CardTitle>Short</CardTitle>
          <CardDescription>One line.</CardDescription>
        </CardHeader>
        <CardFooter>
          <Button size="small">Open</Button>
        </CardFooter>
      </Card>
      <Card>
        <CardHeader>
          <CardTitle>Tallest</CardTitle>
          <CardDescription>It sets the row&apos;s height.</CardDescription>
        </CardHeader>
        <CardContent>
          Reviews close on Friday. Scores are final once a manager signs off, and late reviews count as pending until then. Ask
          HR to reopen a signed review.
        </CardContent>
        <CardFooter>
          <Button size="small">Open</Button>
        </CardFooter>
      </Card>
      <Card>
        <CardHeader>
          <CardTitle>Medium</CardTitle>
          <CardDescription>Two lines of content.</CardDescription>
        </CardHeader>
        <CardContent>Its footer lines up with the others.</CardContent>
        <CardFooter>
          <Button size="small">Open</Button>
        </CardFooter>
      </Card>
    </Stack>
  )
}
```

## Links, one-line titles and attention

`href` on Card makes the whole card a link: its CardTitle becomes the link, so the title is what a screen reader reads, and buttons inside still work on their own. `href` on CardTitle makes only the title a link, in the title's font. `truncate` keeps a title on one line, ending in "…" (or `"fade"` to fade out its last 48px), with the full title on hover and 40px kept before the CardAction. `justify="between"` on CardFooter spreads its children; `attention` rings the card in the brand colour; `as="section"` or `"form"` sets its element. In a stretched card, CardContent grows so the footer sits at the bottom.

```tsx
import { Button, Card, CardAction, CardContent, CardDescription, CardFooter, CardHeader, CardTitle, Grid, GridItem } from "@coditas-ai/sunset-ui"
import { DotsThreeIcon } from "@phosphor-icons/react/ssr"

export default function CardLink() {
  return (
    <Grid>
      <GridItem span={6}>
        <Card href="#">
          <CardHeader>
            <CardTitle truncate="fade">Quarterly review of supplier risk across every region</CardTitle>
            <CardDescription>The whole card opens the paper.</CardDescription>
          </CardHeader>
          <CardContent>Updated 2 hours ago.</CardContent>
          <CardFooter justify="between">
            <span>Ann Brown</span>
            <span>12 pages</span>
          </CardFooter>
        </Card>
      </GridItem>
      <GridItem span={6}>
        <Card attention>
          <CardHeader>
            <CardTitle href="#" truncate>
              A title that is a link and ends with an ellipsis when it is too long
            </CardTitle>
            <CardAction>
              <Button variant="ghost" size="small" square aria-label="More">
                <DotsThreeIcon />
              </Button>
            </CardAction>
          </CardHeader>
          <CardContent>`attention` rings the card for a step to finish.</CardContent>
        </Card>
      </GridItem>
    </Grid>
  )
}
```

## Floating

`floating="bottom-right"` floats the card over the page, 24px from the screen's bottom-right corner, 340px wide and at most half the screen tall, scrolling inside: for a panel that stays in view, such as a list of issues.

```tsx
import { Badge, Card, CardContent, CardHeader, CardTitle, Stack, Text } from "@coditas-ai/sunset-ui"

export default function CardFloating() {
  return (
    // The frame's transform makes it, not the screen, what the fixed card is placed in: on a page it sits in the screen's corner.
    <>
      <Text as="p">The page content scrolls under the panel.</Text>
      <Card floating="bottom-right" size="sm">
        <CardHeader>
          <CardTitle>3 issues</CardTitle>
        </CardHeader>
        <CardContent>
          <Stack gap={2}>
            <span>
              <Badge variant="warning">Warning</Badge> A figure has no source.
            </span>
            <span>
              <Badge variant="destructive">Error</Badge> Section 2 is empty.
            </span>
          </Stack>
        </CardContent>
      </Card>
    </>
  )
}
```

## Long tables and lists

A CardContent that holds a `Table` or a list of `ListRow`s or `Item`s stops at 480px, with a fade and a Show all button that opens it in place (Show less closes it). `maxHeight` sets another cap (a multiple of 4); `collapse={false}` turns it off. Other content is never capped.

```tsx
import { Badge, Card, CardContent, CardDescription, CardHeader, CardTitle, Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@coditas-ai/sunset-ui"

const PEOPLE = ["Asha Rao", "Ben Ortiz", "Chen Wei", "Dana Kim", "Eli Novak", "Fara Haddad", "Gus Lind", "Hana Sato", "Ivo Petrov", "Jia Lin", "Kofi Mensah", "Lena Vogt", "Mia Costa", "Nils Berg", "Omar Aziz", "Pia Moreau", "Quinn Shaw", "Rui Alves", "Sara Holm", "Tom Reyes"]

export default function CardTable() {
  return (
    <Card>
      <CardHeader>
        <CardTitle>Reviews</CardTitle>
        <CardDescription>20 people. The card stops at 480px; Show all opens the rest.</CardDescription>
      </CardHeader>
      <CardContent>
        <Table>
          <TableHeader>
            <TableRow>
              <TableHead>Name</TableHead>
              <TableHead align="right">Score</TableHead>
              <TableHead>Status</TableHead>
            </TableRow>
          </TableHeader>
          <TableBody>
            {PEOPLE.map((name, i) => (
              <TableRow key={name}>
                <TableCell>{name}</TableCell>
                <TableCell align="right">{60 + ((i * 7) % 40)}%</TableCell>
                <TableCell>
                  <Badge variant={i % 5 === 0 ? "warning" : "success"}>{i % 5 === 0 ? "Watch" : "Strong"}</Badge>
                </TableCell>
              </TableRow>
            ))}
          </TableBody>
        </Table>
      </CardContent>
    </Card>
  )
}
```
