---
name: components/accordion.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/accordion.md.

# Accordion

A stack of sections that expand one at a time, or several.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Headings with `button`s (`aria-expanded`) and `region` panels.
- **Keyboard:** Tab moves between headers; Enter or Space toggles; ArrowDown/ArrowUp move between headers; Home/End jump.

## Default

`type="single"` keeps one open; `"multiple"` allows any number.

```tsx
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@coditas-ai/sunset-ui"

export default function AccordionDefault() {
  return (
    <Accordion type="single" collapsible defaultValue="a">
      <AccordionItem value="a">
        <AccordionTrigger>Is it accessible?</AccordionTrigger>
        <AccordionContent>Yes. It follows the WAI-ARIA accordion pattern.</AccordionContent>
      </AccordionItem>
      <AccordionItem value="b">
        <AccordionTrigger>Can I restyle it?</AccordionTrigger>
        <AccordionContent>No. Sunset components look the same in every app.</AccordionContent>
      </AccordionItem>
      <AccordionItem value="c">
        <AccordionTrigger>Can several be open?</AccordionTrigger>
        <AccordionContent>With type=&quot;multiple&quot;, yes.</AccordionContent>
      </AccordionItem>
    </Accordion>
  )
}
```

#### Accordion

| Prop | Type | Default | Description |
|---|---|---|---|
| `defaultValue?` | `string \| string[]` | — | The value of the item whose content is expanded when the accordion is initially rendered. Use `defaultValue` if you do not need to control the state of an accordion. The value of the items whose contents are expanded when the accordion is initially rendered. Use `defaultValue` if you do not need to control the state of an accordion. |
| `dir?` | `Direction` | — | The language read direction. |
| `disabled?` | `boolean` | — | Whether or not an accordion is disabled from user interaction. |
| `onValueChange?` | `((value: string) => void) \| ((value: string[]) => void)` | — | The callback that fires when the state of the accordion changes. |
| `orientation?` | `"horizontal" \| "vertical"` | — | The layout in which the Accordion operates. |
| `type` | `"multiple" \| "single"` | — | — |
| `value?` | `string \| string[]` | — | The controlled stateful value of the accordion item whose content is expanded. The controlled stateful value of the accordion items whose contents are expanded. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AccordionContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AccordionItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `disabled?` | `boolean` | — | Whether or not an accordion item is disabled from user interaction. |
| `value` | `string` | — | A string value for the accordion item. All items within an accordion should use a unique value. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AccordionTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A 20px muted icon before the label, 8px from it (like CardTitle's), hidden from screen readers. The item's AccordionContent then lines up with the label, not the icon. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Icons

`icon` on AccordionTrigger puts a 20px muted icon 8px before the label, hidden from screen readers. The item's content then lines up with the label.

```tsx
import { Accordion, AccordionContent, AccordionItem, AccordionTrigger } from "@coditas-ai/sunset-ui"
import { BookOpenIcon, ListChecksIcon } from "@phosphor-icons/react/ssr"

export default function AccordionIcon() {
  return (
    <Accordion type="single" collapsible defaultValue="sources">
      <AccordionItem value="sources">
        <AccordionTrigger icon={<BookOpenIcon />}>Sources</AccordionTrigger>
        <AccordionContent>Three papers and two interviews. The text lines up with the label, not the icon.</AccordionContent>
      </AccordionItem>
      <AccordionItem value="checks">
        <AccordionTrigger icon={<ListChecksIcon />}>Checks</AccordionTrigger>
        <AccordionContent>Every figure has a source.</AccordionContent>
      </AccordionItem>
    </Accordion>
  )
}
```
