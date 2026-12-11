---
name: components/combobox.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/combobox.md.

# Combobox

A text field that filters a list of options as you type.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Combobox, ComboboxChip, ComboboxChips, ComboboxChipsInput, ComboboxCollection, ComboboxContent, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `ComboboxContent` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** `combobox` input with a `listbox` of `option`; chips have named remove buttons.
- **Keyboard:** Type to filter; ArrowDown opens and moves; Enter selects; Escape closes (a second Escape never clears the value; the × does).
- **Notes:** Label the input (Label or `aria-label`).

## Default

Filters as you type; `value` and `onValueChange` control the selection.

```tsx
"use client"

import * as React from "react"
import { Combobox, ComboboxContent, ComboboxEmpty, ComboboxInput, ComboboxItem, ComboboxList, Stack } from "@coditas-ai/sunset-ui"

const frameworks = ["Next.js", "Remix", "Astro", "Vite", "Nuxt", "SvelteKit"]

export default function ComboboxDefault() {
  const [value, setValue] = React.useState<string | null>(null)
  return (
    <Stack gap={2}>
      <Combobox items={frameworks} value={value} onValueChange={setValue}>
        <ComboboxInput placeholder="Pick a framework…" aria-label="Framework" />
        <ComboboxContent>
          <ComboboxList>
            {(item: string) => (
              <ComboboxItem key={item} value={item}>
                {item}
              </ComboboxItem>
            )}
          </ComboboxList>
          <ComboboxEmpty>No framework found.</ComboboxEmpty>
        </ComboboxContent>
      </Combobox>
      <p style={{ margin: 0, fontSize: "0.8125rem" }}>Selected: {value ?? "none"}</p>
    </Stack>
  )
}
```

#### Combobox

Base UI's Combobox root, with two options for a multiple pick list: `keepOpen` and `keepSearch`. Everything else is Base UI's own (`items`, `multiple`, `value`, `open`, `inputValue`, `filter`, ...).

| Prop | Type | Default | Description |
|---|---|---|---|
| `keepOpen?` | `boolean` | `false` | The list stays open after a pick, so several can be picked in a row (Escape, a click outside or Tab still close it). |
| `keepSearch?` | `boolean` | `false` | The typed search stays in the field after a pick, so the next pick is from the same results. |
| `actionsRef?` | `RefObject<Actions \| null>` | — | A ref to imperative actions. - `unmount`: Manually unmounts the combobox. Call this after any externally controlled closing animation finishes. |
| `autoComplete?` | `string` | — | Provides a hint to the browser for autofill. |
| `autoHighlight?` | `boolean` | — | Whether the first matching item is highlighted automatically while filtering. |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultInputValue?` | `string \| number \| readonly string[]` | — | The uncontrolled input value when initially rendered. |
| `defaultOpen?` | `boolean` | — | Whether the popup is initially open. |
| `defaultValue?` | `NonNullable<ComboboxValueType<Value, Multiple>>` | — | The uncontrolled selected value of the combobox when it's initially rendered. |
| `disabled?` | `boolean` | — | Whether the component should ignore user interaction. |
| `filter?` | `(item: Item, query: string, itemToString?: ((item: Item) => string) \| undefined) => boolean` | — | Filter function used to match items vs input query. Receives the source item, which is the derived value's item when `items` is a `createItems()` collection, and the item itself otherwise. |
| `filteredItems?` | `readonly Item[] \| readonly Group<Item>[]` | — | Filtered items to display in the list. When provided, the list uses these items instead of filtering the `items` prop internally. When `items` is also provided, this array must preserve its flat or grouped structure. With a `createItems()` collection, pass source items rather than derived values. Nullish entries are not supported, as in `items`. Use when you want to control filtering logic externally with the `useFilter()` hook. |
| `form?` | `string` | — | Identifies the form that owns the internal input. Useful when the combobox is rendered outside the form. |
| `grid?` | `boolean` | — | Whether list items are presented in a grid layout. When enabled, arrow keys navigate across rows and columns inferred from DOM rows. |
| `highlightItemOnHover?` | `boolean` | — | Whether moving the pointer over items should highlight them. Disabling this prop allows CSS `:hover` to be differentiated from the `:focus` (`data-highlighted`) state. |
| `id?` | `string` | — | The id of the component. |
| `inline?` | `boolean` | — | Whether the list is rendered inline without using the component's own popup. |
| `inputRef?` | `((instance: HTMLInputElement \| null) => void \| (() => VoidOrUndefinedOnly)) \| RefObject<HTMLInputElement \| null>` | — | A ref to the hidden input element. |
| `inputValue?` | `string \| number \| readonly string[]` | — | The input value of the combobox. Use when controlled. |
| `isItemEqualToValue?` | `(itemValue: Value, value: Value) => boolean` | — | Custom comparison logic used to determine if a combobox item value matches the current selected value. Useful when item values are objects without matching referentially. With a `createItems()` collection, both arguments are derived values. Defaults to `Object.is` comparison. |
| `items?` | `readonly any[] \| readonly Group<any>[] \| ComboboxItemCollection<Item, Value>` | — | The items to be displayed in the list. Can be a flat array of items, an array of groups with items, or a collection created by the `createItems()` function, which derives each item's selection value and label. Nullish entries are not supported: remove them from the data before passing it. |
| `itemToStringLabel?` | `(itemValue: Value) => string` | — | When the item values are objects (`<Combobox.Item value={object}>`), this function converts the object value to a string representation for display in the input. If the shape of the object is `{ value, label }`, the label will be used automatically without needing to specify this prop. With a `createItems()` collection, this receives the derived value, and the collection's `getLabel` takes precedence for values it can resolve. |
| `itemToStringValue?` | `(itemValue: Value) => string` | — | When the item values are objects (`<Combobox.Item value={object}>`), this function converts the object value to a string representation for form submission. If the shape of the object is `{ value, label }`, the value will be used automatically without needing to specify this prop. With a `createItems()` collection, this receives the derived value. |
| `limit?` | `number` | — | The maximum number of items to display in the list. |
| `locale?` | `string \| Locale \| readonly (string \| Locale)[]` | — | The locale to use for string comparison. Defaults to the user's runtime locale. |
| `loopFocus?` | `boolean` | — | Whether to loop keyboard focus back to the input when the end of the list is reached while using the arrow keys. The first item can then be reached by pressing <kbd>ArrowDown</kbd> again from the input, or the last item can be reached by pressing <kbd>ArrowUp</kbd> from the input. The input is always included in the focus loop per [ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/patterns/combobox/). When disabled, focus does not move when on the last element and the user presses <kbd>ArrowDown</kbd>, or when on the first element and the user presses <kbd>ArrowUp</kbd>. |
| `modal?` | `boolean` | — | Determines if the popup enters a modal state when open. - `true`: user interaction is limited to the popup: document page scroll is locked and pointer interactions on outside elements are disabled. - `false`: user interaction with the rest of the document is allowed. |
| `multiple?` | `NonNullable<Multiple>` | — | Whether multiple items can be selected. |
| `name?` | `string` | — | Identifies the field when a form is submitted. |
| `onInputValueChange?` | `(inputValue: string, eventDetails: ChangeEventDetails) => void` | — | Event handler called when the input value changes. |
| `onItemHighlighted?` | `(highlightedValue: Value \| undefined, eventDetails: HighlightEventDetails) => void` | — | Callback fired when an item is highlighted or unhighlighted. Receives the highlighted item value (or `undefined` if no item is highlighted) and event details with a `reason` property describing why the highlight changed. The `reason` can be: - `'keyboard'`: the highlight changed due to keyboard navigation. - `'pointer'`: the highlight changed due to pointer hovering. - `'none'`: the highlight changed programmatically. |
| `onOpenChange?` | `(open: boolean, eventDetails: ChangeEventDetails) => void` | — | Event handler called when the popup is opened or closed. |
| `onOpenChangeComplete?` | `(open: boolean) => void` | — | Event handler called after any animations complete when the popup is opened or closed. |
| `onValueChange?` | `(value: ComboboxValueType<Value, Multiple> \| (Multiple extends true ? never : null), eventDetails: ChangeEventDetails) => void` | — | Event handler called when the selected value of the combobox changes. |
| `open?` | `boolean` | — | Whether the popup is currently open. Use when controlled. |
| `openOnInputClick?` | `boolean` | — | Whether the popup opens when clicking the input. |
| `readOnly?` | `boolean` | — | Whether the user should be unable to choose a different option from the popup. |
| `required?` | `boolean` | — | Whether the user must choose a value before submitting a form. |
| `value?` | `NonNullable<ComboboxValueType<Value, Multiple>>` | — | The selected value of the combobox. Use when controlled. |
| `virtualized?` | `boolean` | — | Whether the items are being externally virtualized. |

#### ComboboxCollection

| Prop | Type | Default | Description |
|---|---|---|---|
| `children` | `(item: any, index: number) => ReactNode` | — | — |

#### ComboboxContent

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `Align` | — | How to align the popup relative to the specified side. |
| `alignOffset?` | `number \| OffsetFunction` | — | Additional offset along the alignment axis in pixels. Also accepts a function that returns the offset to read the dimensions of the anchor and positioner elements, along with its side and alignment. |
| `anchor?` | `Element \| VirtualElement \| RefObject<Element \| null> \| (() => Element \| VirtualElement \| null)` | — | An element to position the popup against. By default, the popup will be positioned against the trigger. |
| `finalFocus?` | `boolean \| RefObject<HTMLElement \| null> \| ((closeType: InteractionType) => boolean \| void \| HTMLElement \| null)` | — | Determines the element to focus when the popup is closed. |
| `initialFocus?` | `boolean \| RefObject<HTMLElement \| null> \| ((openType: InteractionType) => boolean \| void \| HTMLElement \| null)` | — | Determines the element to focus when the popup is opened. |
| `side?` | `Side` | — | Which side of the anchor element to align the popup against. May automatically change to avoid collisions. |
| `sideOffset?` | `number \| OffsetFunction` | — | Distance between the anchor and the popup in pixels. Also accepts a function that returns the distance to read the dimensions of the anchor and positioner elements, along with its side and alignment. |
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxEmpty

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `items?` | `readonly any[]` | — | Items to be rendered within this group. When provided, child `Collection` components will use these items. |
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxInput

| Prop | Type | Default | Description |
|---|---|---|---|
| `fullWidth?` | `boolean` | — | Stretch to fill the width of its container. For any other specific width, wrap ComboboxInput in a container of that width (the same pattern as SelectTrigger's fullWidth). |
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | Before the text: an icon, or the picked item's small Avatar (SLOTIFY-G029). Decorative: hidden from screen readers, as the text names the value. |
| `showClear?` | `boolean` | `false` | Show an × button that clears the input and selection. It appears only while there's text or a selection, and replaces the chevron while it's shown. |
| `showTrigger?` | `boolean` | `true` | Show the chevron button at the end of the input that opens the list. |
| `disabled?` | `boolean` | — | Whether the component should ignore user interaction. |
| … | | | Plus 303 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `disabled?` | `boolean` | — | Whether the component should ignore user interaction. |
| `index?` | `number` | — | The index of the item in the list. Improves performance when specified by avoiding the need to calculate the index automatically from the DOM. |
| `nativeButton?` | `boolean` | — | Whether the component renders a native `<button>` element when replacing it via the `render` prop. Set to `true` if the rendered element is a native button. |
| `onClick?` | `(event: BaseUIEvent<MouseEvent<HTMLDivElement, MouseEvent>>) => void` | — | An optional click handler for the item when selected. It fires when clicking the item with the pointer, as well as when pressing `Enter` with the keyboard if the item is highlighted when the `Input` or `List` element has focus. |
| `value?` | `any` | — | A unique value that identifies this item. |
| … | | | Plus 272 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxLabel

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxList

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...> \| ((item: any, index: number) => ReactNode)` | — | — |
| … | | | Plus 274 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxSelectAll

A "Select all" row for a multiple Combobox, at the top of ComboboxContent (SLOTIFY-G005). It shows checked when every item is picked and a dash when some are; you keep the value, so set it in `onSelectAllChange`.

| Prop | Type | Default | Description |
|---|---|---|---|
| `onSelectAllChange` | `(selectAll: boolean) => void` | — | Called with `true` to pick every item, `false` to clear the picks. |
| `selectedCount` | `number` | — | How many items are picked now. |
| `total` | `number` | — | How many items can be picked. |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| `orientation?` | `Orientation` | — | The orientation of the separator. |
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `disabled?` | `boolean` | — | Whether the component should ignore user interaction. |
| `nativeButton?` | `boolean` | — | Whether the component renders a native `<button>` element when replacing it via the `render` prop. Set to `false` if the rendered element is not a button (for example, `<div>`). |
| … | | | Plus 284 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### useComboboxAnchor

```ts
() => RefObject<HTMLDivElement | null>
```

## Server-side search

For options that come from a server: pass `filter={null}` so Combobox shows the `items` you give it instead of filtering them, run your search in `onInputValueChange` and set `items` from the result. Show progress in a `ComboboxStatus` above the list (it is read out politely to screen readers). Keep the selected option in `items`, or the input loses its label when the results change. The example fakes a server with a timeout.

```tsx
"use client"

import * as React from "react"
import { Combobox, ComboboxContent, ComboboxInput, ComboboxItem, ComboboxList, ComboboxStatus, Stack } from "@coditas-ai/sunset-ui"

const ALL = ["Acme Corp", "Apex Labs", "Birch & Co", "Cobalt Systems", "Delta Freight", "Evergreen Foods", "Fathom Analytics", "Granite Works", "Harbor Logistics", "Ironwood Capital"]

// Stands in for a request: waits, then returns the companies that match.
function fakeSearch(query: string): Promise<string[]> {
  return new Promise((resolve) => setTimeout(() => resolve(ALL.filter((c) => c.toLowerCase().includes(query.toLowerCase()))), 600))
}

export default function ComboboxServerSearch() {
  const [value, setValue] = React.useState<string | null>(null)
  const [results, setResults] = React.useState<string[]>([])
  const [loading, setLoading] = React.useState(false)
  const latest = React.useRef(0)

  function search(query: string) {
    const id = ++latest.current
    if (!query) {
      setResults([])
      setLoading(false)
      return
    }
    setLoading(true)
    fakeSearch(query).then((found) => {
      if (id !== latest.current) return // a newer search is running
      setResults(found)
      setLoading(false)
    })
  }

  // The selected company stays in `items` so the input can still show it once the results change.
  const items = value && !results.includes(value) ? [value, ...results] : results

  return (
    <Stack gap={2}>
      <Combobox items={items} filter={null} value={value} onValueChange={setValue} onInputValueChange={search}>
        <ComboboxInput placeholder="Search companies…" aria-label="Company" />
        <ComboboxContent>
          <ComboboxStatus>{loading ? "Searching…" : results.length === 0 ? "Type to search." : null}</ComboboxStatus>
          <ComboboxList>
            {(item: string) => (
              <ComboboxItem key={item} value={item}>
                {item}
              </ComboboxItem>
            )}
          </ComboboxList>
        </ComboboxContent>
      </Combobox>
      <p style={{ margin: 0, fontSize: "0.8125rem" }}>Selected: {value ?? "none"}</p>
    </Stack>
  )
}
```

#### ComboboxStatus

A line of status in the list for options that load from a server, such as "Searching…" (read out politely to screen readers). Keep it rendered and change its children; it takes no space while empty. Put it inside `ComboboxContent`, above the `ComboboxList`.

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Several values

`multiple` on Combobox picks several. Show the picks as `ComboboxChip`s inside `ComboboxChips`, with `ComboboxChipsInput` to type in, and anchor `ComboboxContent` to the chips field (`anchor`). `value` is then an array.

```tsx
"use client"

import * as React from "react"
import {
  Combobox,
  ComboboxChip,
  ComboboxChips,
  ComboboxChipsInput,
  ComboboxContent,
  ComboboxEmpty,
  ComboboxItem,
  ComboboxList,
  ComboboxValue,
} from "@coditas-ai/sunset-ui"

const PEOPLE = ["Ada Lovelace", "Grace Hopper", "Alan Turing", "Katherine Johnson", "Linus Torvalds"]

// Several values: `multiple`, the picks as chips in ComboboxChips, and the list anchored to the chips field.
export default function ComboboxMultiple() {
  const [value, setValue] = React.useState<string[]>(["Ada Lovelace"])
  const anchor = React.useRef<HTMLDivElement>(null)
  return (
    <Combobox items={PEOPLE} multiple value={value} onValueChange={setValue}>
      <ComboboxChips ref={anchor}>
        <ComboboxValue>
          {(picked: string[]) => picked.map((name) => <ComboboxChip key={name}>{name}</ComboboxChip>)}
        </ComboboxValue>
        <ComboboxChipsInput placeholder="Add people" aria-label="Reviewers" />
      </ComboboxChips>
      <ComboboxContent anchor={anchor}>
        <ComboboxEmpty>No one found.</ComboboxEmpty>
        <ComboboxList>
          {(name: string) => (
            <ComboboxItem key={name} value={name}>
              {name}
            </ComboboxItem>
          )}
        </ComboboxList>
      </ComboboxContent>
    </Combobox>
  )
}
```

#### ComboboxChips

| Prop | Type | Default | Description |
|---|---|---|---|
| `maxChips?` | `number` | `all` | Show at most this many chips, then a "+N" for the rest, so a long selection doesn't grow the field (SLOTIFY-G007, Codisoc G17). The rest stay selected. |
| `singleLine?` | `boolean` | `false` | Keeps the field one line tall (40px), for a filter in a toolbar: chips that don't fit hide behind a "+N", and the field never grows (LNDOV-G013). |
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxChip

| Prop | Type | Default | Description |
|---|---|---|---|
| `showRemove?` | `boolean` | `true` | Show an × on the chip that removes it from the selection. |
| … | | | Plus 275 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxChipsInput

| Prop | Type | Default | Description |
|---|---|---|---|
| `disabled?` | `boolean` | — | Whether the component should ignore user interaction. |
| … | | | Plus 304 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ComboboxValue

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...> \| ((selectedValue: any) => ReactNode)` | — | Accepts a function that returns a `ReactNode` to format the selected value. Treat the value as read-only: in `multiple` mode it may be a shared frozen array when nothing is selected. |
| `placeholder?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | The placeholder value to display when no value is selected. This is overridden by `children` if specified, or by a null item's label in `items`. |

## Width

`fullWidth` matters only in a flex row, where the input otherwise shrinks to its content. In a block, flex-column or grid container it already fills the container, with or without `fullWidth`.

```tsx
import { Combobox, ComboboxContent, ComboboxInput, ComboboxItem, ComboboxList, Stack } from "@coditas-ai/sunset-ui"

const items = ["One", "Two", "Three"]

function Picker({ fullWidth, label }: { fullWidth?: boolean; label: string }) {
  return (
    <Combobox items={items}>
      <ComboboxInput placeholder={label} aria-label={label} fullWidth={fullWidth} />
      <ComboboxContent>
        <ComboboxList>{(item: string) => <ComboboxItem key={item} value={item}>{item}</ComboboxItem>}</ComboboxList>
      </ComboboxContent>
    </Combobox>
  )
}

const box = { width: "26.25rem", padding: "var(--sunset-space-2)", border: "1px dashed var(--sunset-border)", borderRadius: "0.5rem" }

export default function ComboboxWidth() {
  return (
    <Stack gap={3}>
      <div style={{ ...box, display: "flex", gap: "var(--sunset-space-2)" }}>
        <Picker label="Flex row: shrinks to content" />
      </div>
      <div style={{ ...box, display: "flex", gap: "var(--sunset-space-2)" }}>
        <Picker label="Flex row + fullWidth: fills it" fullWidth />
      </div>
      <div style={box}>
        <Picker label="Block container: fills it, fullWidth or not" />
      </div>
    </Stack>
  )
}
```

## Select all, +N and staying open

`ComboboxSelectAll` at the top of the list picks or clears every item (you set the value in `onSelectAllChange`). `maxChips` on ComboboxChips shows that many chips, then "+N". `keepOpen` on Combobox keeps the list open after each pick, and `keepSearch` keeps the typed text, so several can be picked from one search (Escape, Tab or a click outside still close it).

```tsx
"use client"

import * as React from "react"
import {
  Combobox,
  ComboboxChip,
  ComboboxChips,
  ComboboxChipsInput,
  ComboboxContent,
  ComboboxEmpty,
  ComboboxItem,
  ComboboxList,
  ComboboxSelectAll,
  ComboboxValue,
} from "@coditas-ai/sunset-ui"

const STACKS = ["React", "Angular", "Vue", "Node", "Java", "Python", "Go"]

// Select all at the top, two chips then "+N", and the list kept open with the search kept after each pick.
export default function ComboboxSelectAllPreview() {
  const [value, setValue] = React.useState<string[]>(["React", "Node", "Java"])
  const anchor = React.useRef<HTMLDivElement>(null)
  return (
    <Combobox
      items={STACKS}
      multiple
      value={value}
      onValueChange={setValue}
      keepOpen
      keepSearch
    >
      <ComboboxChips ref={anchor} maxChips={2}>
        <ComboboxValue>
          {(picked: string[]) => picked.map((name) => <ComboboxChip key={name}>{name}</ComboboxChip>)}
        </ComboboxValue>
        <ComboboxChipsInput placeholder="Add stacks" aria-label="Tech stacks" />
      </ComboboxChips>
      <ComboboxContent anchor={anchor}>
        <ComboboxSelectAll
          selectedCount={value.length}
          total={STACKS.length}
          onSelectAllChange={(all) => setValue(all ? STACKS : [])}
        />
        <ComboboxEmpty>No stack found.</ComboboxEmpty>
        <ComboboxList>
          {(name: string) => (
            <ComboboxItem key={name} value={name}>
              {name}
            </ComboboxItem>
          )}
        </ComboboxList>
      </ComboboxContent>
    </Combobox>
  )
}
```

## In a toolbar

`icon` on ComboboxInput sits before the text, such as the picked person's small Avatar. `singleLine` on ComboboxChips keeps the field one line tall: chips that don't fit hide behind a "+N", for a filter in a toolbar.

```tsx
"use client"

import * as React from "react"
import { Avatar, AvatarFallback, Combobox, ComboboxChip, ComboboxChips, ComboboxChipsInput, ComboboxContent, ComboboxInput, ComboboxItem, ComboboxList, ComboboxValue, Grid, GridItem } from "@coditas-ai/sunset-ui"

const PEOPLE = ["Ada Lovelace", "Grace Hopper", "Alan Turing", "Katherine Johnson", "Edsger Dijkstra"]

export default function ComboboxToolbar() {
  const anchor = React.useRef<HTMLDivElement>(null)
  return (
    <Grid gap={2}>
      <GridItem span={5}>
        <Combobox items={PEOPLE} defaultValue="Ada Lovelace">
          <ComboboxInput
            fullWidth
            aria-label="Owner"
            icon={
              <Avatar size="sm">
                <AvatarFallback>AL</AvatarFallback>
              </Avatar>
            }
          />
          <ComboboxContent>
            <ComboboxList>{(p: string) => <ComboboxItem key={p} value={p}>{p}</ComboboxItem>}</ComboboxList>
          </ComboboxContent>
        </Combobox>
      </GridItem>
      <GridItem span={7}>
        <Combobox items={PEOPLE} multiple defaultValue={PEOPLE.slice(0, 4)}>
          <ComboboxChips ref={anchor} singleLine>
            <ComboboxValue>{(values: string[]) => values.map((v) => <ComboboxChip key={v}>{v}</ComboboxChip>)}</ComboboxValue>
            <ComboboxChipsInput aria-label="Reviewers" />
          </ComboboxChips>
          <ComboboxContent anchor={anchor}>
            <ComboboxList>{(p: string) => <ComboboxItem key={p} value={p}>{p}</ComboboxItem>}</ComboboxList>
          </ComboboxContent>
        </Combobox>
      </GridItem>
    </Grid>
  )
}
```
