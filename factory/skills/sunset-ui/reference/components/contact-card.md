---
name: components/contact-card.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/contact-card.md.

# ContactCard

A person's contact details in a card: avatar, name, role and company, email and phone, and an optional row of actions.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ContactCard } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content with `mailto:` and `tel:` links, and the actions you pass.
- **Keyboard:** Tab moves through the links and actions.

## Default

`name` gives the heading and the avatar's initials (`src` adds a picture). `role` and `company` share a line; `email` and `phone` are links. Everything but `name` is optional. Display only.

```tsx
import { ContactCard } from "@coditas-ai/sunset-ui"

export default function ContactCardDefault() {
  return (
    <ContactCard name="Asha Rao" role="Chief Technology Officer" company="Acme Corp" email="asha.rao@acme.example" phone="+91 98765 43210" />
  )
}
```

#### ContactCard

A person's contact details in a card: a 40px avatar, the name, the role and company, and the email and phone as links. Display only. Pass `Button`s (size small) as `actions` for a row at the bottom.

| Prop | Type | Default | Description |
|---|---|---|---|
| `actions?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A row of `Button`s at the bottom (use size small). |
| `as?` | `"div" \| "form" \| "section"` | `"div"` | The element it renders: `section` for a region of a page, `form` for a card that is a form (it then takes `onSubmit`). |
| `attention?` | `boolean` | `false` | Draws a 2px brand ring round the card, to call attention to it (a step to finish, a new result). |
| `company?` | `string` | `none` | Their company, after the role with a dot between. |
| `email?` | `string` | `none` | An email address, shown as a `mailto:` link. |
| `floating?` | `"bottom-right"` | `none` | `bottom-right` floats the card over the page, 24px from the screen's bottom-right corner, 340px wide (narrower on a small screen) and at most half the screen tall, scrolling inside when taller. For a panel that stays in view (issues, a chat). |
| `href?` | `string` | `none` | Makes the whole card a link: its CardTitle becomes the link (so the name read out is the title), stretched over the card, with a hover and a focus ring. Buttons and links inside the card still work on their own. |
| `name` | `string` | — | The person's name: shown as the heading, and the source of the avatar's initials. |
| `phone?` | `string` | `none` | A phone number, shown as a `tel:` link. |
| `size?` | `"default" \| "sm"` | `"default"` | `sm` tightens the card's spacing (16px instead of 24px) and shrinks the title text (16px instead of 24px). |
| `src?` | `string` | `none` | The avatar's picture URL. Without it, or if it fails to load, the initials show. |
| `surface?` | `"deep" \| "default"` | `"default"` | `deep` is a card with its own surface: one step darker than a normal card in dark, one step tinted in light. Text, badges and buttons inside follow it with no extra styling, and cards nested inside keep the normal surface. |
| `target?` | `string` | — | Where the link opens (with `href`), e.g. `"_blank"`. |
| `tone?` | `"destructive" \| "info" \| "success" \| "warning"` | `none` | Tints the card's background and outline for a state: `success`, `warning`, `info` or `destructive`. |
| `variant?` | `"default" \| "outline"` | `"default"` | `outline` is a card with a 1px border and no fill, blur or shadow: for grouping content inside another card (a day in an activity feed, a set of settings). It takes the colours of what it sits on. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Actions

`actions` adds a row of buttons at the bottom. Use size small buttons inside a card.

```tsx
import { Button, ContactCard } from "@coditas-ai/sunset-ui"

export default function ContactCardActions() {
  return (
    <ContactCard
      name="Dev Patel"
      role="Head of Procurement"
      company="Northwind"
      email="dev.patel@northwind.example"
      phone="+91 91234 56789"
      actions={
        <>
          <Button size="small">Message</Button>
          <Button size="small" variant="secondary">
            Schedule call
          </Button>
        </>
      }
    />
  )
}
```
