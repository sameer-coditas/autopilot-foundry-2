---
name: components/attachment.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/attachment.md.

# Attachment

A file attached to a message, with upload progress.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Attachment, AttachmentAction, AttachmentActions, AttachmentContent, AttachmentDescription, AttachmentGroup, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A row with the file's name, state and named actions.
- **Keyboard:** Tab moves through its actions.
- **Notes:** An image in AttachmentMedia is your `<img>`: give it `alt` (the jsx-a11y lint catches a missing one).

## Default

Media, a title, a description and actions.

```tsx
import { FileTextIcon, XIcon } from "@phosphor-icons/react/ssr"
import {
  Attachment,
  AttachmentAction,
  AttachmentActions,
  AttachmentContent,
  AttachmentDescription,
  AttachmentGroup,
  AttachmentMedia,
  AttachmentTitle,
} from "@coditas-ai/sunset-ui"

export default function AttachmentDefault() {
  return (
    <AttachmentGroup>
      {(["done", "uploading", "error"] as const).map((state) => (
        <Attachment key={state} state={state}>
          <AttachmentMedia variant="icon"><FileTextIcon weight="duotone" /></AttachmentMedia>
          <AttachmentContent>
            <AttachmentTitle>report.pdf</AttachmentTitle>
            <AttachmentDescription>{state}</AttachmentDescription>
          </AttachmentContent>
          <AttachmentActions>
            <AttachmentAction square aria-label="Remove"><XIcon /></AttachmentAction>
          </AttachmentActions>
        </Attachment>
      ))}
    </AttachmentGroup>
  )
}
```

#### Attachment

| Prop | Type | Default | Description |
|---|---|---|---|
| `orientation?` | `"horizontal" \| "vertical"` | `"horizontal"` | `horizontal`: a row, at least 160px wide. `vertical`: a 96px-wide tile (120px with a title) with the media on top and actions pinned to the corner. |
| `size?` | `"default" \| "sm" \| "xs"` | `"default"` | Padding, gap and text size: `default` (14px text), `sm` (12px text, 32px media) or `xs` (12px text, 28px media, tighter corners). |
| `state?` | `"done" \| "error" \| "idle" \| "processing" \| "uploading"` | `"done"` | Upload lifecycle, shown through styling only (no spinner or progress bar is rendered for you): `idle` has a dashed border; `uploading` and `processing` shimmer the title and dim image media to 60%; `error` tints the border, media and description red; `done` is the plain finished look. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AttachmentAction

| Prop | Type | Default | Description |
|---|---|---|---|
| `fullWidth?` | `boolean` | — | Stretch to fill the width of its container. |
| `href?` | `string` | — | Render an `<a>` instead of a `<button>`, e.g. for a Button used as a link. |
| `loading?` | `boolean` | `false` | Shows a spinner in place of the label and ignores clicks. The button keeps its width, so nothing around it moves. |
| `noHover?` | `boolean` | — | Suppress hover feedback entirely — for controls that shouldn't visually react on hover. |
| `pressed?` | `boolean` | — | For a button that toggles something on and off (a filter, Bold): `true` shows it pressed (a light primary tint) and sets `aria-pressed`; `false` sets `aria-pressed="false"`. Leave it out for an ordinary button (PMS2-G009). |
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"small"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `square?` | `boolean` | — | Equal width/height for that size, no horizontal padding — an icon-only button. |
| `target?` | `string` | — | Where to open the link (e.g. `"_blank"`). Only meaningful together with `href`. |
| `trailing?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | At the end of the button, after the label: a count, a shortcut, a chevron. The label then starts at the left and this sits at the right: with `fullWidth`, a menu-like row. |
| `unavailable?` | `boolean` | `false` | Looks unavailable (faded, `aria-disabled`) but still takes clicks and focus: for an action that explains on click why it can't run yet ("Add a source first"). Use `disabled` when it should do nothing. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"ghost"` | Visual style, as for Button's `variant`. |
| `wrap?` | `boolean` | `false` | Lets a long label take more lines (the button grows) instead of staying on one. |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AttachmentActions

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AttachmentContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AttachmentDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AttachmentGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AttachmentMedia

| Prop | Type | Default | Description |
|---|---|---|---|
| `variant?` | `"icon" \| "image"` | `"icon"` | `icon`: a 40px muted square for an icon or spinner. `image`: fills the square with a child `<img>`, cropped to cover, and dimmed to 60% until the attachment's `state` is `done` or `idle`. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AttachmentTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AttachmentTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
