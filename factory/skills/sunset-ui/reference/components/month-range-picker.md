---
name: components/month-range-picker.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/month-range-picker.md.

# MonthRangePicker

A field that opens a year of months to pick a range of whole months.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { MonthRangePicker, MonthRangePickerProps } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `MonthRangePicker` renders into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** A trigger `button` (named by its label and value) and a dialog with 12 month buttons, each named with its year, and named previous/next year buttons.
- **Keyboard:** Enter opens; Tab moves through the months; Enter picks; Escape closes and returns focus.

## Default

The first click picks the start month, the second the end (a second click before the start swaps them), and the popover closes. `value` is `{ from, to }`, each a local `Date` on the 1st of its month, with `onValueChange` (or `defaultValue`). The arrows page by year; `minDate` and `maxDate` disable the months outside them; `clearable` adds an × that clears it.

```tsx
import { MonthRangePicker } from "@coditas-ai/sunset-ui"

export default function MonthRangePickerDefault() {
  return <MonthRangePicker aria-label="Reporting period" defaultValue={{ from: new Date(2026, 0, 1), to: new Date(2026, 2, 1) }} clearable />
}
```

#### MonthRangePicker

A field that opens a year of months to pick a range of whole months: the first click picks the start, the second the end.

| Prop | Type | Default | Description |
|---|---|---|---|
| `clearable?` | `boolean` | `false` | An × in the trigger that clears the picked range. |
| `defaultValue?` | `DateRange` | `none` | The months a picker starts with when `value` isn't set. |
| `fullWidth?` | `boolean` | `false` | Stretch the trigger to fill the width of its container. |
| `locale?` | `string` | `"en-US"` | BCP 47 locale for the month names, e.g. `"en-GB"`. |
| `maxDate?` | `Date` | `none` | Latest month that can be picked (any day in it). |
| `minDate?` | `Date` | `none` | Earliest month that can be picked (any day in it). |
| `onValueChange?` | `(range: DateRange \| undefined) => void` | — | Called as the range changes (once for the start, again for the end). The popover closes when both are picked. |
| `placeholder?` | `string` | `"Pick months"` | Text shown while nothing is picked. |
| `value?` | `DateRange` | — | The picked months, for a controlled picker: each a local `Date` on the 1st of its month; `to` unset while only the start is picked. |
| … | | | Plus 283 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MonthRangePickerProps

```ts
Omit<Sealed<DetailedHTMLProps<ButtonHTMLAttributes<HTMLButtonElement>, HTMLButtonElement>>, "children" | "defaultValue" | "onChange" | "type" | "value"> & { value?: DateRange | undefined; defaultValue?: DateRange | undefined; onValueChange?: ((range: DateRange | undefined) => void) | undefined; minDate?: Date | undefined; maxDate?: Date | undefined; locale?: string | undefined; placeholder?: string | undefined; fullWidth?: boolean | undefined; clearable?: boolean | undefined; }
```
