---
name: components/collapsible.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/collapsible.md.

# Collapsible

Shows and hides a section of content.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Collapsible, CollapsibleContent, CollapsibleTrigger } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A `button` with `aria-expanded` and `aria-controls`, and its panel. With `maxHeight`: the content, and a Show all / Show less `button` with `aria-expanded`.
- **Keyboard:** Tab reaches it; Enter or Space activates it.

## Default

A trigger toggles the content open and closed.

```tsx
import { CaretUpDownIcon } from "@phosphor-icons/react/ssr"
import { Button, Collapsible, CollapsibleContent, CollapsibleTrigger, Stack } from "@coditas-ai/sunset-ui"

export default function CollapsibleDefault() {
  return (
    <Collapsible>
      <Stack direction="row" align="center" justify="between" gap={0}>
        <strong>3 starred repositories</strong>
        <CollapsibleTrigger>
          <Button variant="ghost" size="small" square aria-label="Toggle">
            <CaretUpDownIcon />
          </Button>
        </CollapsibleTrigger>
      </Stack>
      <p>sunset-ui</p>
      <CollapsibleContent>
        <p>sunset-docs</p>
        <p>sunset-fixtures</p>
      </CollapsibleContent>
    </Collapsible>
  )
}
```

#### Collapsible

| Prop | Type | Default | Description |
|---|---|---|---|
| `maxHeight?` | `number` | `none` | A show-more for any content: its children are cut at this height in px, with a fade and a Show all button that opens them in place (and Show less to close). Content that fits is shown whole, with no button. `open`, `defaultOpen` and `onOpenChange` work as usual. No CollapsibleTrigger or CollapsibleContent then. |
| `defaultOpen?` | `boolean` | — | — |
| `disabled?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CollapsibleContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CollapsibleTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `row?` | `boolean` | `false` | A full-width row: the text at the left and a chevron at the right that turns as it opens, with a hover fill. For plain text children, such as a section heading that hides its content. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Show more

`maxHeight` makes a show-more for any content, anywhere: content taller than it is cut there with a fade, and Show all opens it in place (Show less closes it). Content that fits is shown whole. The fade takes the fill of the card or page it sits on. No CollapsibleTrigger or CollapsibleContent then.

```tsx
import { Collapsible } from "@coditas-ai/sunset-ui"

export default function CollapsibleMaxHeight() {
  return (
    <Collapsible maxHeight={120}>
      <p style={{ margin: 0 }}>
        Write a two-page brief for the procurement team. Start with the three suppliers whose delivery times slipped
        this quarter, then compare their contract terms with the two alternatives we shortlisted in March. Keep the
        figures in a table, say which of them you would renew, and end with the questions legal still has to answer
        before the renewal date. Use plain words: the readers are not specialists.
      </p>
    </Collapsible>
  )
}
```

## Row trigger

`row` on CollapsibleTrigger makes a full-width row from plain text: the text at the left, a chevron at the right that turns as it opens, and a hover fill.

```tsx
import { Collapsible, CollapsibleContent, CollapsibleTrigger, Text } from "@coditas-ai/sunset-ui"

export default function CollapsibleRow() {
  return (
    <Collapsible defaultOpen>
      <CollapsibleTrigger row>Advanced settings</CollapsibleTrigger>
      <CollapsibleContent>
        <Text as="p" size="sm" tone="muted">Retries, timeouts and the webhook secret.</Text>
      </CollapsibleContent>
    </Collapsible>
  )
}
```
