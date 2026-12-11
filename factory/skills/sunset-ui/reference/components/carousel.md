---
name: components/carousel.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/carousel.md.

# Carousel

Slides content horizontally or vertically, one or several at a time.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Carousel, CarouselContent, CarouselItem, CarouselNext, CarouselPrevious, CarouselApi, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- useCarousel must be used within a <Carousel />

## Accessibility

- **Roles:** `region` with `aria-roledescription="carousel"`; slides are `group`s; previous/next are named buttons.
- **Keyboard:** Tab reaches the buttons; ArrowLeft/ArrowRight move between slides when it has focus.

## Default

Arrow keys and the previous and next buttons move it.

```tsx
import { Carousel, CarouselContent, CarouselItem, CarouselNext, CarouselPrevious } from "@coditas-ai/sunset-ui"

const slide = { display: "grid", placeItems: "center", height: "8.75rem", borderRadius: "0.75rem", border: "1px solid var(--sunset-border)", fontSize: "1.75rem" }

export default function CarouselDefault() {
  return (
    <Carousel>
      <CarouselContent>
        {[1, 2, 3, 4, 5].map((n) => (
          <CarouselItem key={n}>
            <div style={slide}>{n}</div>
          </CarouselItem>
        ))}
      </CarouselContent>
      <CarouselPrevious />
      <CarouselNext />
    </Carousel>
  )
}
```

#### Carousel

| Prop | Type | Default | Description |
|---|---|---|---|
| `itemsPerView?` | `1 \| 2 \| 4 \| 3` | `1` | How many items are visible at once — translates to each CarouselItem's basis. |
| `opts?` | `Partial<OptionsType>` | — | Options passed to Embla Carousel (e.g. `{ loop: true, align: "start" }`). Its `axis` is ignored: `orientation` decides the direction. |
| `orientation?` | `"horizontal" \| "vertical"` | `"horizontal"` | Scroll direction. `vertical` stacks the items and moves the arrows above and below. The keyboard follows the axis: Left/Right arrow keys when horizontal, Up/Down when vertical. A vertical carousel only scrolls with a `height` or `maxHeight` on CarouselContent. |
| `plugins?` | `CreatePluginType<LoosePluginType, {}>[]` | — | Embla Carousel plugins, e.g. `[Autoplay({ delay: 4000 })]`. |
| `setApi?` | `(api: EmblaCarouselType \| undefined) => void` | — | Called with the Embla API once the carousel has mounted, for driving it yourself (`scrollTo`, `selectedScrollSnap`, `on("select", …)`). |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CarouselContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `height?` | `string \| number` | — | Fixed height of the slide track (number = px, or any CSS length string), as on ScrollArea. **This is what makes a vertical carousel scroll**: without `height` or `maxHeight` the track grows to fit every slide, so there is nothing to scroll. Slides then fill it. The visible area is 16px shorter than `height`, because the 16px gap between slides comes out of the top. On a horizontal carousel it fixes the carousel's height instead, and slides stretch to it. |
| `maxHeight?` | `string \| number` | — | Maximum height of the slide track, as on ScrollArea. On a vertical carousel, slides keep their own height and the track shows up to this much of them (less the same 16px gap), scrolling through the rest. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CarouselItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `width?` | `string \| number` | `none` | A fixed width for this slide (a number in px or any CSS length), such as cards of 280px, instead of a share of `itemsPerView`. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CarouselNext

| Prop | Type | Default | Description |
|---|---|---|---|
| `fullWidth?` | `boolean` | — | Stretch to fill the width of its container. |
| `loading?` | `boolean` | `false` | Shows a spinner in place of the label and ignores clicks. The button keeps its width, so nothing around it moves. |
| `noHover?` | `boolean` | — | Suppress hover feedback entirely — for controls that shouldn't visually react on hover. |
| `pressed?` | `boolean` | — | For a button that toggles something on and off (a filter, Bold): `true` shows it pressed (a light primary tint) and sets `aria-pressed`; `false` sets `aria-pressed="false"`. Leave it out for an ordinary button (PMS2-G009). |
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"small"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `square?` | `boolean` | — | Equal width/height for that size, no horizontal padding — an icon-only button. |
| `target?` | `string` | — | Where to open the link (e.g. `"_blank"`). Only meaningful together with `href`. |
| `trailing?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | At the end of the button, after the label: a count, a shortcut, a chevron. The label then starts at the left and this sits at the right: with `fullWidth`, a menu-like row. |
| `unavailable?` | `boolean` | `false` | Looks unavailable (faded, `aria-disabled`) but still takes clicks and focus: for an action that explains on click why it can't run yet ("Add a source first"). Use `disabled` when it should do nothing. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"secondary"` | Visual style, as for Button's `variant`. |
| `wrap?` | `boolean` | `false` | Lets a long label take more lines (the button grows) instead of staying on one. |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CarouselPrevious

| Prop | Type | Default | Description |
|---|---|---|---|
| `fullWidth?` | `boolean` | — | Stretch to fill the width of its container. |
| `loading?` | `boolean` | `false` | Shows a spinner in place of the label and ignores clicks. The button keeps its width, so nothing around it moves. |
| `noHover?` | `boolean` | — | Suppress hover feedback entirely — for controls that shouldn't visually react on hover. |
| `pressed?` | `boolean` | — | For a button that toggles something on and off (a filter, Bold): `true` shows it pressed (a light primary tint) and sets `aria-pressed`; `false` sets `aria-pressed="false"`. Leave it out for an ordinary button (PMS2-G009). |
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"small"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `square?` | `boolean` | — | Equal width/height for that size, no horizontal padding — an icon-only button. |
| `target?` | `string` | — | Where to open the link (e.g. `"_blank"`). Only meaningful together with `href`. |
| `trailing?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | At the end of the button, after the label: a count, a shortcut, a chevron. The label then starts at the left and this sits at the right: with `fullWidth`, a menu-like row. |
| `unavailable?` | `boolean` | `false` | Looks unavailable (faded, `aria-disabled`) but still takes clicks and focus: for an action that explains on click why it can't run yet ("Add a source first"). Use `disabled` when it should do nothing. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"secondary"` | Visual style, as for Button's `variant`. |
| `wrap?` | `boolean` | `false` | Lets a long label take more lines (the button grows) instead of staying on one. |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CarouselApi

```ts
EmblaCarouselType | undefined
```

#### useCarousel

```ts
() => CarouselContextProps
```

## Items per view

`itemsPerView` shows 1, 2, 3 or 4 slides at a time.

```tsx
import { Carousel, CarouselContent, CarouselItem, CarouselNext, CarouselPrevious } from "@coditas-ai/sunset-ui"

const slide = { display: "grid", placeItems: "center", height: "6.25rem", borderRadius: "0.75rem", border: "1px solid var(--sunset-border)", fontSize: "1.375rem" }

export default function CarouselItemsPerView() {
  return (
    <Carousel itemsPerView={3}>
      <CarouselContent>
        {Array.from({ length: 8 }, (_, i) => (
          <CarouselItem key={i}>
            <div style={slide}>{i + 1}</div>
          </CarouselItem>
        ))}
      </CarouselContent>
      <CarouselPrevious />
      <CarouselNext />
    </Carousel>
  )
}
```

## Vertical

`orientation="vertical"` needs a `height` (or `maxHeight`) on CarouselContent to scroll. Up and Down move it.

```tsx
import { Carousel, CarouselContent, CarouselItem, CarouselNext, CarouselPrevious } from "@coditas-ai/sunset-ui"

const slide = { display: "grid", placeItems: "center", height: "100%", borderRadius: "0.75rem", border: "1px solid var(--sunset-border)", fontSize: "1.375rem" }

export default function CarouselVertical() {
  return (
    <Carousel orientation="vertical">
      <CarouselContent height={200}>
        {[1, 2, 3, 4].map((n) => (
          <CarouselItem key={n}>
            <div style={slide}>{n}</div>
          </CarouselItem>
        ))}
      </CarouselContent>
      <CarouselPrevious />
      <CarouselNext />
    </Carousel>
  )
}
```

## Fixed slide width

`width` on CarouselItem fixes a slide's width (a number in px or any CSS length), such as cards of 220px, instead of a share of `itemsPerView`. Slides then show as many as fit.

```tsx
import { Card, CardContent, CardHeader, CardTitle, Carousel, CarouselContent, CarouselItem, CarouselNext, CarouselPrevious } from "@coditas-ai/sunset-ui"

const ITEMS = ["Onboarding", "Billing", "Reports", "Teams", "Security"]

export default function CarouselItemWidth() {
  return (
    <Carousel>
      <CarouselContent>
        {ITEMS.map((t) => (
          <CarouselItem key={t} width={220}>
            <Card size="sm">
              <CardHeader><CardTitle>{t}</CardTitle></CardHeader>
              <CardContent>A guide in five steps.</CardContent>
            </Card>
          </CarouselItem>
        ))}
      </CarouselContent>
      <CarouselPrevious />
      <CarouselNext />
    </Carousel>
  )
}
```
