---
name: components/command.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/command.md.

# Command

A searchable list of commands, inline or as a dialog.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Command, CommandDialog, CommandEmpty, CommandGroup, CommandInput, CommandItem, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `CommandDialog` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** A `combobox` input controlling a `listbox` of `option` in `group`s.
- **Keyboard:** Type to filter; ArrowDown/ArrowUp move the selection while focus stays in the input; Enter runs the selected item.

## Default

Filters as you type; `CommandDialog` opens it over the page.

```tsx
import { Command, CommandEmpty, CommandGroup, CommandInput, CommandItem, CommandList, CommandSeparator, CommandShortcut } from "@coditas-ai/sunset-ui"

export default function CommandDefault() {
  return (
    <Command>
      <CommandInput placeholder="Type a command…" />
      <CommandList>
        <CommandEmpty>No results.</CommandEmpty>
        <CommandGroup heading="Suggestions">
          <CommandItem>Calendar</CommandItem>
          <CommandItem>Search emoji</CommandItem>
        </CommandGroup>
        <CommandSeparator />
        <CommandGroup heading="Settings">
          <CommandItem>
            Profile <CommandShortcut>⌘P</CommandShortcut>
          </CommandItem>
        </CommandGroup>
      </CommandList>
    </Command>
  )
}
```

#### Command

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `disablePointerSelection?` | `boolean` | — | Optionally set to `true` to disable selection via pointer events. |
| `filter?` | `CommandFilter` | — | Custom filter function for whether each command menu item should matches the given search query. It should return a number between 0 and 1, with 1 being the best match and 0 being hidden entirely. By default, uses the `command-score` library. |
| `label?` | `string` | — | Accessible label for this command menu. Not shown visibly. |
| `loop?` | `boolean` | — | Optionally set to `true` to turn on looping around when using the arrow keys. |
| `onValueChange?` | `(value: string) => void` | — | Event handler called when the selected item of the menu changes. |
| `shouldFilter?` | `boolean` | — | Optionally set to `false` to turn off the automatic filtering and sorting. If `false`, you must conditionally render valid items based on the search query yourself. |
| `value?` | `string` | — | Optional controlled state of the selected command menu item. |
| `vimBindings?` | `boolean` | — | Set to `false` to disable ctrl+n/j/p/k shortcuts. Defaults to `true`. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CommandDialog

| Prop | Type | Default | Description |
|---|---|---|---|
| `closeOnSelect?` | `boolean` | `false` | Close the dialog once an item is picked (by click or Enter), after its `onSelect` runs. |
| `confirmDiscard?` | `boolean` | `false` | Ask "Discard changes?" before the dialog closes (× button, Escape, a click outside, or a `DialogClose`) after the user has changed anything inside it: typed in a field, or picked in a Select, Combobox, Checkbox, Switch, RadioGroup, Slider, DatePicker or Dropzone. Closing with `setOpen(false)` on a controlled `open` (for example after saving) skips the check, and every reopen starts clean. |
| `description?` | `string` | `"Search for a command to run..."` | The dialog's accessible description, announced by screen readers but not shown on screen. |
| `showCloseButton?` | `boolean` | `false` | Show an × button in the top-right corner that closes the dialog. |
| `title?` | `string` | `"Command Palette"` | The dialog's accessible title, announced by screen readers but not shown on screen. |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultOpen?` | `boolean` | — | — |
| `modal?` | `boolean` | — | — |
| `onOpenChange?` | `(open: boolean) => void` | — | — |
| `open?` | `boolean` | — | — |
| `disablePointerSelection?` | `boolean` | — | Optionally set to `true` to disable selection via pointer events. |
| `filter?` | `CommandFilter` | — | Custom filter function for whether each command menu item should matches the given search query. It should return a number between 0 and 1, with 1 being the best match and 0 being hidden entirely. By default, uses the `command-score` library. |
| `label?` | `string` | — | Accessible label for this command menu. Not shown visibly. |
| `loop?` | `boolean` | — | Optionally set to `true` to turn on looping around when using the arrow keys. |
| `onValueChange?` | `(value: string) => void` | — | Event handler called when the selected item of the menu changes. |
| `shouldFilter?` | `boolean` | — | Optionally set to `false` to turn off the automatic filtering and sorting. If `false`, you must conditionally render valid items based on the search query yourself. |
| `value?` | `string` | — | Optional controlled state of the selected command menu item. |
| `vimBindings?` | `boolean` | — | Set to `false` to disable ctrl+n/j/p/k shortcuts. Defaults to `true`. |

#### CommandEmpty

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CommandGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `forceMount?` | `boolean` | — | Whether this group is forcibly rendered regardless of filtering. |
| `heading?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Optional heading to render for this group. |
| `value?` | `string` | — | If no heading is provided, you must provide a value that is unique for this group. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CommandInput

| Prop | Type | Default | Description |
|---|---|---|---|
| `onValueChange?` | `(search: string) => void` | — | Event handler called when the search value changes. |
| `value?` | `string` | — | Optional controlled state for the value of the search input. |
| … | | | Plus 305 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CommandItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `disabled?` | `boolean` | — | Whether this item is currently disabled. |
| `forceMount?` | `boolean` | — | Whether this item is forcibly rendered regardless of filtering. |
| `keywords?` | `string[]` | — | Optional keywords to match against when filtering. |
| `onSelect?` | `(value: string) => void` | — | Event handler for when this item is selected, either via click or keyboard selection. |
| `value?` | `string` | — | A unique value for this item. If no value is provided, it will be inferred from `children` or the rendered `textContent`. If your `textContent` changes between renders, you _must_ provide a stable, unique `value`. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CommandList

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `label?` | `string` | — | Accessible label for this List of suggestions. Not shown visibly. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CommandSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| `alwaysRender?` | `boolean` | — | Whether this separator should always be rendered. Useful if you disable automatic filtering. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### CommandShortcut

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
