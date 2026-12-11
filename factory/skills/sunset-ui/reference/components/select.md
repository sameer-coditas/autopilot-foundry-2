---
name: components/select.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/select.md.

# Select

Picks one option from a list in a popup.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Select, SelectContent, SelectGroup, SelectItem, SelectLabel, SelectScrollDownButton, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `SelectContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `combobox` trigger and a `listbox` of `option`.
- **Keyboard:** Tab reaches it; Enter, Space or ArrowDown opens; arrows move; typing jumps; Enter selects; Escape closes and returns focus.
- **Notes:** Label the trigger (Label or `aria-label`).

## Default

Options can be grouped and labelled.

```tsx
import { Select, SelectContent, SelectGroup, SelectItem, SelectLabel, SelectSeparator, SelectTrigger, SelectValue, Stack } from "@coditas-ai/sunset-ui"

export default function SelectDefault() {
  return (
    <Stack gap={3}>
      <Select>
        <SelectTrigger aria-label="Fruit">
          <SelectValue placeholder="Pick a fruit" />
        </SelectTrigger>
        <SelectContent>
          <SelectGroup>
            <SelectLabel>Fruit</SelectLabel>
            <SelectItem value="apple">Apple</SelectItem>
            <SelectItem value="banana">Banana</SelectItem>
          </SelectGroup>
          <SelectSeparator />
          <SelectGroup>
            <SelectLabel>Vegetables</SelectLabel>
            <SelectItem value="carrot">Carrot</SelectItem>
          </SelectGroup>
        </SelectContent>
      </Select>
      <Select>
        <SelectTrigger fullWidth aria-label="Size">
          <SelectValue placeholder="Small, full width" />
        </SelectTrigger>
        <SelectContent>
          <SelectItem value="a">Option A</SelectItem>
          <SelectItem value="b">Option B</SelectItem>
        </SelectContent>
      </Select>
    </Stack>
  )
}
```

#### Select

| Prop | Type | Default | Description |
|---|---|---|---|
| `autoComplete?` | `string` | — | — |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `defaultValue?` | `string` | — | — |
| `dir?` | `Direction` | — | — |
| `disabled?` | `boolean` | — | — |
| `form?` | `string` | — | — |
| `name?` | `string` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `onValueChange?` | `(value: string) => void` | — | — |
| `open?` | `boolean` | — | — |
| `required?` | `boolean` | — | — |
| `value?` | `string` | — | — |

#### SelectContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `forceMount?` | `true` | — | Used to force mounting when more control is needed. Useful when controlling animation with React animation libraries. |
| `onCloseAutoFocus?` | `(event: Event) => void` | — | Event handler called when auto-focusing on close. Can be prevented. |
| `onEscapeKeyDown?` | `(event: KeyboardEvent) => void` | — | Event handler called when the escape key is down. Can be prevented. |
| `onPointerDownOutside?` | `(event: PointerDownOutsideEvent) => void` | — | Event handler called when the a `pointerdown` event happens outside of the `DismissableLayer`. Can be prevented. |
| `position?` | `"item-aligned" \| "popper"` | — | — |
| `align?` | `"center" \| "end" \| "start"` | — | — |
| `alignOffset?` | `number` | — | — |
| `arrowPadding?` | `number` | — | — |
| `avoidCollisions?` | `boolean` | — | — |
| `collisionBoundary?` | `Element \| Boundary[]` | — | — |
| `collisionPadding?` | `number \| Partial<Record<"bottom" \| "left" \| "right" \| "top", number>>` | — | — |
| `hideWhenDetached?` | `boolean` | — | — |
| `side?` | `"bottom" \| "left" \| "right" \| "top"` | — | — |
| `sideOffset?` | `number` | — | — |
| `sticky?` | `"always" \| "partial"` | — | — |
| `updatePositionStrategy?` | `"always" \| "optimized"` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SelectGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SelectItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `description?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A muted line under the label, such as a plan's price or a person's role. Not shown in the trigger. |
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | An icon or a small Avatar before the label. Shown in the trigger too, with the label. |
| `reason?` | `string` | — | Why the item can't be chosen, shown under its label. Meant for a `disabled` item. It is not part of the value shown in the trigger. |
| `disabled?` | `boolean` | — | — |
| `textValue?` | `string` | — | — |
| `value` | `string` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SelectLabel

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SelectScrollDownButton

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SelectScrollUpButton

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SelectSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SelectTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `fullWidth?` | `boolean` | — | Stretch to fill the width of its container. For any other specific width, wrap SelectTrigger in a container of that width (the sanctioned pattern — see PACKAGING_PLAN.md). |
| `success?` | `boolean` | `false` | A green border once the choice is checked and accepted (an error uses `aria-invalid`). |
| `wrap?` | `boolean` | `false` | Lets a long value take two lines (the field grows) instead of one cut line. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SelectValue

| Prop | Type | Default | Description |
|---|---|---|---|
| `placeholder?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Disabled reason

`reason` on a `disabled` SelectItem shows why it can't be chosen, as secondary text under its label.

```tsx
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@coditas-ai/sunset-ui"

export default function SelectDisabledReason() {
  return (
    <Select>
      <SelectTrigger aria-label="Plan">
        <SelectValue placeholder="Pick a plan" />
      </SelectTrigger>
      <SelectContent>
        <SelectItem value="free">Free</SelectItem>
        <SelectItem value="team">Team</SelectItem>
        <SelectItem value="enterprise" disabled reason="Contact sales to enable">
          Enterprise
        </SelectItem>
      </SelectContent>
    </Select>
  )
}
```

## Rich options and long values

`icon` on SelectItem puts an icon or a small Avatar before the label, in the list and the trigger; `description` adds a muted line under it, in the list only. The list is at most 20rem wide (or the trigger's width), and a long option wraps. `wrap` on SelectTrigger lets a long value take two lines; `success` gives it a green border. An item can't have an empty value (`""` is the cleared state): use a word such as `"none"` for a "No owner" option.

```tsx
import { LightningIcon, RocketLaunchIcon, StarIcon } from "@phosphor-icons/react"
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from "@coditas-ai/sunset-ui"

export default function SelectRich() {
  return (
      <Select defaultValue="growth">
        <SelectTrigger wrap success fullWidth aria-label="Plan">
          <SelectValue />
        </SelectTrigger>
        <SelectContent position="popper">
          <SelectItem value="starter" icon={<StarIcon />} description="Free, up to 3 people">
            Starter
          </SelectItem>
          <SelectItem value="growth" icon={<LightningIcon />} description="$20 a person, a month">
            Growth, for teams that publish every week
          </SelectItem>
          <SelectItem value="scale" icon={<RocketLaunchIcon />} description="Talk to us">
            Scale
          </SelectItem>
        </SelectContent>
      </Select>
  )
}
```
