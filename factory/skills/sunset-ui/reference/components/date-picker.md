---
name: components/date-picker.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/date-picker.md.

# DatePicker

A field that opens a calendar to pick a date, a date and time, a date range or a time.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { DatePicker, DateRangePicker, DateTimePicker, TimePicker, DatePickerProps, DateRangePickerProps, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `DatePicker`, `DateRangePicker`, `DateTimePicker`, `TimePicker` render into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.

## Accessibility

- **Roles:** A trigger `button` named by its label and the shown date ("Due date, Sep 24, 2026"), and a Calendar in a dialog.
- **Keyboard:** Enter opens; the calendar's keys apply; Escape closes and returns focus.

## Default

`value` and `onValueChange` control the date (or `defaultValue` to start with one). Values are local `Date` objects in the viewer's time zone, not UTC.

```tsx
"use client"

import * as React from "react"
import { DatePicker } from "@coditas-ai/sunset-ui"

export default function DatePickerDefault() {
  const [date, setDate] = React.useState<Date | undefined>(new Date(2026, 8, 24))
  return (
    <DatePicker value={date} onValueChange={setDate} aria-label="Due date" fullWidth />
  )
}
```

#### DatePicker

| Prop | Type | Default | Description |
|---|---|---|---|
| `clearable?` | `boolean` | `false` | An × in the trigger that clears the picked value (VENDR-G033). |
| `counts?` | `Record<string, number>` | `none` | A small number under the date (how many slots that day has), keyed `YYYY-MM-DD`. SLOTIFY-G015. |
| `defaultMonth?` | `Date` | — | Month the calendar opens on when nothing is picked. Default: the current month. |
| `defaultValue?` | `Date` | `none` | The date a picker starts with when `value` isn't set. |
| `footer?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | Under the calendar, above a divider: such as "Today" and "Clear" buttons. |
| `format?` | `string` | — | How the trigger writes a date, from `d`/`dd` (day), `M`/`MM`/`MMM`/`MMMM` (month) and `yy`/`yyyy` (year), e.g. `"dd/MM/yyyy"` gives 04/12/2026 (MISA-G006, PMS2-G020, VENDR-G032, Codisoc G19). Default: the locale's short date ("Dec 4, 2026"). |
| `fullWidth?` | `boolean` | `false` | Stretch the trigger to fill the width of its container. |
| `locale?` | `string` | `"en-US"` | BCP 47 locale for the text in the trigger, e.g. `"en-GB"`. |
| `markers?` | `Record<string, CalendarMarker>` | `none` | A dot under the date on the days that have something (a booking, a reminder), keyed `YYYY-MM-DD`: `{ "2026-12-04": { tone: "destructive", label: "Room booked" } }`. LNDOV-G023, PMOL-G014. Shows on a calendar that picks dates (`mode` set, as in DatePicker) and on one that only shows them (no `mode`). |
| `maxDate?` | `Date` | `none` | Latest date that can be picked; later days are disabled. |
| `minDate?` | `Date` | `none` | Earliest date that can be picked; earlier days are disabled. |
| `onOpenChange?` | `(open: boolean) => void` | — | Called when the calendar opens or closes. |
| `onValueChange?` | `(date: Date \| undefined) => void` | — | Called with the picked date. |
| `open?` | `boolean` | — | Whether the calendar is open, for a controlled picker. Default: the picker opens and closes itself. |
| `placeholder?` | `string` | — | Text shown while nothing is picked. Default: the component's own ("Pick a date", ...). |
| `value?` | `Date` | — | The picked date, for a controlled picker. A local `Date`; its time is ignored. |
| … | | | Plus 283 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DatePickerProps

```ts
TriggerProps & { placeholder?: string | undefined; locale?: string | undefined; fullWidth?: boolean | undefined; format?: string | undefined; clearable?: boolean | undefined; } & PickerPopover & { value?: Date | undefined; defaultValue?: Date | undefined; onValueChange?: ((date: Date | undefined) => void) | undefined; minDate?: Date | undefined; maxDate?: Date | undefined; defaultMonth?: Date | undefined; } & Pick<SealedUnion<DayPickerProps, "classNames" | "components" | "modifiersClassNames" | "modifiersStyles" | "styles"> & { buttonVariant?: "default" | "destructive" | "ghost" | "link" | "link-destructive" | "link-muted" | "outline-destructive" | "primary-outline" | "secondary" | null | undefined; markers?: Record<string, CalendarMarker> | undefined; counts?: Record<string, number> | undefined; fill?: boolean | undefined; }, "counts" | "markers">
```

#### DateRangePickerProps

```ts
TriggerProps & { placeholder?: string | undefined; locale?: string | undefined; fullWidth?: boolean | undefined; format?: string | undefined; clearable?: boolean | undefined; } & PickerPopover & { value?: DateRange | undefined; defaultValue?: DateRange | undefined; onValueChange?: ((range: DateRange | undefined) => void) | undefined; minDate?: Date | undefined; maxDate?: Date | undefined; defaultMonth?: Date | undefined; } & Pick<SealedUnion<DayPickerProps, "classNames" | "components" | "modifiersClassNames" | "modifiersStyles" | "styles"> & { buttonVariant?: "default" | "destructive" | "ghost" | "link" | "link-destructive" | "link-muted" | "outline-destructive" | "primary-outline" | "secondary" | null | undefined; markers?: Record<string, CalendarMarker> | undefined; counts?: Record<string, number> | undefined; fill?: boolean | undefined; }, "counts" | "markers">
```

#### DateTimePickerProps

```ts
Omit<PickerBase, "clearable" | "format"> & { value?: Date | undefined; defaultValue?: Date | undefined; onValueChange?: ((date: Date | undefined) => void) | undefined; hourCycle?: 12 | 24 | undefined; minuteStep?: number | undefined; minDate?: Date | undefined; maxDate?: Date | undefined; defaultMonth?: Date | undefined; }
```

#### TimePickerProps

```ts
Omit<Sealed<DetailedHTMLProps<HTMLAttributes<HTMLDivElement>, HTMLDivElement>>, "defaultValue" | "onChange"> & { value?: string | undefined; defaultValue?: string | undefined; onValueChange?: ((time: string) => void) | undefined; hourCycle?: 12 | 24 | undefined; minuteStep?: number | undefined; disabled?: boolean | undefined; }
```

#### DateRange

A range of dates. Unlike {@link DateInterval}, the range ends are included.

```ts
{ from: Date | undefined; to?: Date | undefined; }
```

## Date range

`DateRangePicker` shows two months; `value` is `{ from, to }`. The popover closes once both ends are picked.

```tsx
"use client"

import * as React from "react"
import { DateRangePicker } from "@coditas-ai/sunset-ui"

export default function DatePickerRange() {
  const [range, setRange] = React.useState<React.ComponentProps<typeof DateRangePicker>["value"]>({
    from: new Date(2026, 8, 24),
    to: new Date(2026, 9, 2),
  })
  return <DateRangePicker value={range} onValueChange={setRange} aria-label="Dates" />
}
```

#### DateRangePicker

| Prop | Type | Default | Description |
|---|---|---|---|
| `clearable?` | `boolean` | `false` | An × in the trigger that clears the picked value (VENDR-G033). |
| `counts?` | `Record<string, number>` | `none` | A small number under the date (how many slots that day has), keyed `YYYY-MM-DD`. SLOTIFY-G015. |
| `defaultMonth?` | `Date` | — | First month shown when nothing is picked; the next month sits beside it. Default: the current month. |
| `defaultValue?` | `DateRange` | `none` | The range a picker starts with when `value` isn't set. |
| `footer?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | Under the calendar, above a divider: such as "Today" and "Clear" buttons. |
| `format?` | `string` | — | How the trigger writes a date, from `d`/`dd` (day), `M`/`MM`/`MMM`/`MMMM` (month) and `yy`/`yyyy` (year), e.g. `"dd/MM/yyyy"` gives 04/12/2026 (MISA-G006, PMS2-G020, VENDR-G032, Codisoc G19). Default: the locale's short date ("Dec 4, 2026"). |
| `fullWidth?` | `boolean` | `false` | Stretch the trigger to fill the width of its container. |
| `locale?` | `string` | `"en-US"` | BCP 47 locale for the text in the trigger, e.g. `"en-GB"`. |
| `markers?` | `Record<string, CalendarMarker>` | `none` | A dot under the date on the days that have something (a booking, a reminder), keyed `YYYY-MM-DD`: `{ "2026-12-04": { tone: "destructive", label: "Room booked" } }`. LNDOV-G023, PMOL-G014. Shows on a calendar that picks dates (`mode` set, as in DatePicker) and on one that only shows them (no `mode`). |
| `maxDate?` | `Date` | `none` | Latest date that can be picked. |
| `minDate?` | `Date` | `none` | Earliest date that can be picked. |
| `onOpenChange?` | `(open: boolean) => void` | — | Called when the calendar opens or closes. |
| `onValueChange?` | `(range: DateRange \| undefined) => void` | — | Called as the range changes (once for the start, again for the end). The popover closes when both are picked. |
| `open?` | `boolean` | — | Whether the calendar is open, for a controlled picker. Default: the picker opens and closes itself. |
| `placeholder?` | `string` | — | Text shown while nothing is picked. Default: the component's own ("Pick a date", ...). |
| `value?` | `DateRange` | — | The picked range, for a controlled picker: local `Date`s, `to` unset while only the start is picked. |
| … | | | Plus 283 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Time

`TimePicker` is three selects, so it works with the keyboard. `value` is a 24-hour `"HH:mm"` string; `hourCycle={24}` drops AM/PM.

```tsx
"use client"

import * as React from "react"
import { TimePicker } from "@coditas-ai/sunset-ui"

export default function DatePickerTime() {
  const [time, setTime] = React.useState("14:30")
  return (
    <>
      <TimePicker value={time} onValueChange={setTime} />
      <TimePicker defaultValue="09:00" hourCycle={24} minuteStep={15} />
    </>
  )
}
```

#### TimePicker

| Prop | Type | Default | Description |
|---|---|---|---|
| `defaultValue?` | `string` | `none` | The time a picker starts with when `value` isn't set. |
| `disabled?` | `boolean` | `false` | Disable all the selects. |
| `hourCycle?` | `12 \| 24` | `12` | `12` shows an AM/PM select, `24` doesn't. |
| `minuteStep?` | `number` | `5` | Gap between the minutes offered, in minutes (a value that isn't on the step still shows). |
| `onValueChange?` | `(time: string) => void` | — | Called with the time as `"HH:mm"`. Picking only the hour (or only the minute) first sets the other to 0. |
| `value?` | `string` | — | The time as 24-hour `"HH:mm"`, e.g. `"14:30"`, for a controlled picker. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Date and time

`DateTimePicker` puts a time under the calendar. Picking a day keeps the time already chosen.

```tsx
"use client"

import * as React from "react"
import { DateTimePicker } from "@coditas-ai/sunset-ui"

export default function DatePickerDateTime() {
  const [date, setDate] = React.useState<Date | undefined>(new Date(2026, 8, 24, 14, 30))
  return <DateTimePicker value={date} onValueChange={setDate} aria-label="Starts at" />
}
```

#### DateTimePicker

| Prop | Type | Default | Description |
|---|---|---|---|
| `defaultMonth?` | `Date` | — | Month the calendar opens on when nothing is picked. Default: the current month. |
| `defaultValue?` | `Date` | `none` | The date and time a picker starts with when `value` isn't set. |
| `fullWidth?` | `boolean` | `false` | Stretch the trigger to fill the width of its container. |
| `hourCycle?` | `12 \| 24` | `12` | `12` shows an AM/PM select, `24` doesn't. |
| `locale?` | `string` | `"en-US"` | BCP 47 locale for the text in the trigger, e.g. `"en-GB"`. |
| `maxDate?` | `Date` | `none` | Latest date that can be picked (the time of day isn't checked). |
| `minDate?` | `Date` | `none` | Earliest date that can be picked (the time of day isn't checked). |
| `minuteStep?` | `number` | `5` | Gap between the minutes offered, in minutes. |
| `onValueChange?` | `(date: Date \| undefined) => void` | — | Called with the new date and time. Picking a day keeps the time already chosen (00:00 for the first pick). |
| `placeholder?` | `string` | — | Text shown while nothing is picked. Default: the component's own ("Pick a date", ...). |
| `value?` | `Date` | — | The picked date and time, for a controlled picker. A local `Date`. |
| … | | | Plus 283 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Format and clear

`format` writes the date in the trigger from `d`/`dd`, `M`/`MM`/`MMM`/`MMMM` and `yy`/`yyyy`, such as `"dd/MM/yyyy"`. `clearable` adds an × that clears the value. `markers` and `counts` pass through to the Calendar.

```tsx
import { DatePicker, DateRangePicker, Stack } from "@coditas-ai/sunset-ui"

export default function DatePickerFormat() {
  return (
    <Stack align="center" gap={3}>
      <DatePicker defaultValue={new Date(2026, 11, 4)} format="dd/MM/yyyy" clearable aria-label="Due date" />
      <DateRangePicker defaultValue={{ from: new Date(2026, 11, 1), to: new Date(2026, 11, 12) }} format="d MMM yyyy" clearable aria-label="Period" />
    </Stack>
  )
}
```

## Footer and controlled open

`footer` sits under the calendar, above a divider: such as Clear and Today buttons. `open` and `onOpenChange` let the app open and close it (DateRangePicker takes them too). The value and prop types are exported: `DateRange`, `DatePickerProps`, `DateRangePickerProps`, `DateTimePickerProps`, `TimePickerProps`.

```tsx
"use client"

import * as React from "react"
import { Button, DatePicker } from "@coditas-ai/sunset-ui"

export default function DatePickerFooter() {
  const [date, setDate] = React.useState<Date | undefined>()
  const [open, setOpen] = React.useState(false)
  return (
    <DatePicker
      aria-label="Due date"
      value={date}
      onValueChange={setDate}
      open={open}
      onOpenChange={setOpen}
      footer={
        <>
          <Button size="small" variant="ghost" onClick={() => setDate(undefined)}>Clear</Button>
          <Button
            size="small"
            variant="secondary"
            onClick={() => {
              setDate(new Date())
              setOpen(false)
            }}
          >
            Today
          </Button>
        </>
      }
    />
  )
}
```
