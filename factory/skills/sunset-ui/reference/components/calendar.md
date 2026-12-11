---
name: components/calendar.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/calendar.md.

# Calendar

A month grid for picking a date, several dates or a range.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Calendar, CalendarDayButton } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `grid` of day buttons, named "30 August 2026, Sunday" (plus today, selected, counts and markers).
- **Keyboard:** Arrows move by day and week; PageUp/PageDown by month; Home/End to the week's ends; Enter or Space selects.

## Default

`mode` chooses single, multiple or range selection.

```tsx
"use client"

import * as React from "react"
import { Calendar } from "@coditas-ai/sunset-ui"

export default function CalendarDefault() {
  const [date, setDate] = React.useState<Date | undefined>(new Date(2026, 8, 24))
  return (
    <Calendar mode="single" selected={date} onSelect={setDate} defaultMonth={new Date(2026, 8, 1)} />
  )
}
```

#### Calendar

| Prop | Type | Default | Description |
|---|---|---|---|
| `buttonVariant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"ghost"` | Button `variant` for the previous/next month arrows (the day cells are always ghost). |
| `counts?` | `Record<string, number>` | `none` | A small number under the date (how many slots that day has), keyed `YYYY-MM-DD`. SLOTIFY-G015. |
| `fill?` | `boolean` | — | Takes its container's width, the days growing to share it (28px at least), for a calendar in a side panel or a card. Default: `false` (as wide as its days). |
| `markers?` | `Record<string, CalendarMarker>` | `none` | A dot under the date on the days that have something (a booking, a reminder), keyed `YYYY-MM-DD`: `{ "2026-12-04": { tone: "destructive", label: "Room booked" } }`. LNDOV-G023, PMOL-G014. Shows on a calendar that picks dates (`mode` set, as in DatePicker) and on one that only shows them (no `mode`). |
| `animate?` | `boolean` | — | Animate navigating between months. |
| `aria-label?` | `string` | — | The aria-label attribute to add to the container element. |
| `aria-labelledby?` | `string` | — | The aria-labelledby attribute to add to the container element. |
| `autoFocus?` | `boolean` | — | When a selection mode is set, DayPicker will focus the first selected day (if set) or today's date (if not disabled). |
| `broadcastCalendar?` | `boolean` | — | Display the weeks in the month following the broadcast calendar. Setting this prop will ignore {@link weekStartsOn} (always Monday) and {@link showOutsideDays} will default to true. |
| `captionLayout?` | `"dropdown" \| "dropdown-months" \| "dropdown-years" \| "label"` | — | Show dropdowns to navigate between months or years. |
| `dateLib?` | `Partial<DateLib>` | — | Replace the default date library with a custom one. Experimental: not guaranteed to be stable (may not respect semver). |
| `defaultMonth?` | `Date` | — | The initial month to show in the calendar. |
| `dir?` | `string` | — | The text direction of the calendar. Use `ltr` for left-to-right (default) or `rtl` for right-to-left. |
| `disabled?` | `Matcher \| Matcher[]` | — | Apply the `disabled` modifier to the matching days. Disabled days cannot be selected when in a selection mode is set. |
| `disableNavigation?` | `boolean` | — | Disable the navigation between months. This prop won't hide the navigation: to hide the navigation, use {@link hideNavigation}. |
| `endMonth?` | `Date` | — | The latest month to end the month navigation. |
| `firstWeekContainsDate?` | `1 \| 4` | — | The day of January that is always in the first week of the year. |
| `fixedWeeks?` | `boolean` | — | Display always 6 weeks per each month, regardless of the month’s number of weeks. Weeks will be filled with the days from the next month. |
| `footer?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Add a footer to the calendar, acting as a live region. |
| `formatters?` | `Partial<Formatters>` | — | Formatters used to format dates to strings. Use this prop to override the default functions. |
| `hidden?` | `Matcher \| Matcher[]` | — | Apply the `hidden` modifier to the matching days. Will hide them from the calendar. |
| `hideNavigation?` | `boolean` | — | Hide the navigation buttons. This prop won't disable the navigation: to disable the navigation, use {@link disableNavigation}. |
| `hideWeekdays?` | `boolean` | — | Hide the row displaying the weekday row header. |
| `id?` | `string` | — | A unique id to add to the root element. |
| `ISOWeek?` | `boolean` | — | Use ISO week dates instead of the locale setting. Setting this prop will ignore `weekStartsOn` and `firstWeekContainsDate`. |
| `labels?` | `Partial<Labels>` | — | Labels creators to override the defaults. Use this prop to customize the aria-label attributes in DayPicker. |
| `lang?` | `string` | — | Add the language tag to the container element. |
| `locale?` | `Partial<DayPickerLocale>` | — | The locale object used to localize dates. Pass a locale from `react-day-picker/locale` to localize the calendar. |
| `mode?` | `"multiple" \| "range" \| "single"` | — | Enable the selection of a single day, multiple days, or a range of days. |
| `modifiers?` | `Record<string, Matcher \| Matcher[] \| undefined>` | — | Add modifiers to the matching days. |
| `month?` | `Date` | — | The month displayed in the calendar. |
| `navLayout?` | `"after" \| "around"` | — | Adjust the positioning of the navigation buttons. |
| `nonce?` | `string` | — | A cryptographic nonce ("number used once") which can be used by Content Security Policy for the inline `style` attributes. |
| `noonSafe?` | `boolean` | — | Keep calendar math at noon in the configured {@link timeZone} to avoid historical second-level offsets drifting dates across midnight. |
| `numberOfMonths?` | `number` | — | The number of displayed months. |
| `numerals?` | `Numerals` | — | The numeral system to use when formatting dates. |
| `onDayBlur?` | `DayEventHandler<FocusEvent<Element, Element>>` | — | Event handler when a day is blurred. |
| `onDayClick?` | `DayEventHandler<MouseEvent<Element, MouseEvent>>` | — | Event handler when a day is clicked. |
| `onDayFocus?` | `DayEventHandler<FocusEvent<Element, Element>>` | — | Event handler when a day is focused. |
| `onDayKeyDown?` | `DayEventHandler<KeyboardEvent<Element>>` | — | Event handler when a key is pressed on a day. |
| `onDayMouseEnter?` | `DayEventHandler<MouseEvent<Element, MouseEvent>>` | — | Event handler when the mouse enters a day. |
| `onDayMouseLeave?` | `DayEventHandler<MouseEvent<Element, MouseEvent>>` | — | Event handler when the mouse leaves a day. |
| `onMonthChange?` | `MonthChangeEventHandler` | — | Event fired when the user navigates between months. |
| `onNextClick?` | `MonthChangeEventHandler` | — | Event handler when the next month button is clicked. |
| `onPrevClick?` | `MonthChangeEventHandler` | — | Event handler when the previous month button is clicked. |
| `pagedNavigation?` | `boolean` | — | Paginate the month navigation displaying the `numberOfMonths` at a time. |
| `required?` | `boolean` | — | Whether the selection is required. |
| `reverseMonths?` | `boolean` | — | Render the months in reversed order (when {@link numberOfMonths} is set) to display the most recent month first. |
| `reverseYears?` | `boolean` | — | Reverse the order of years in the dropdown when using `captionLayout="dropdown"` or `captionLayout="dropdown-years"`. |
| `role?` | `"application" \| "dialog"` | — | The role attribute to add to the container element. |
| `showOutsideDays?` | `boolean` | — | Show the outside days (days falling in the next or the previous month). |
| `showWeekNumber?` | `boolean` | — | Show the week numbers column. Weeks are numbered according to the local week index. |
| `startMonth?` | `Date` | — | The earliest month to start the month navigation. |
| `timeZone?` | `string` | — | The time zone (IANA or UTC offset) to use in the calendar (experimental). |
| `title?` | `string` | — | Add a `title` attribute to the container element. |
| `today?` | `Date` | — | The today’s date. Default is the current date. This date will get the `today` modifier to style the day. |
| `useAdditionalDayOfYearTokens?` | `boolean` | — | Enable `YY` and `YYYY` for day of year tokens when formatting or parsing dates. |
| `useAdditionalWeekYearTokens?` | `boolean` | — | Enable `DD` and `DDDD` for week year tokens when formatting or parsing dates. |
| `weekStartsOn?` | `0 \| 1 \| 5 \| 2 \| 4 \| 3 \| 6` | — | The index of the first day of the week (0 - Sunday). Overrides the locale's default. |

#### CalendarDayButton

| Prop | Type | Default | Description |
|---|---|---|---|
| `day` | `CalendarDay` | — | The day to render. |
| `modifiers` | `Modifiers` | — | The modifiers to apply to the day. |
| … | | | Plus 286 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Markers and counts

`markers` puts a dot under the date on the days that have something, keyed `YYYY-MM-DD`, with a `tone` and a `label` read out with the day. `counts` shows a small number under the date, such as free slots. Both show on a calendar that picks dates (`mode` set) and on one that only shows them (no `mode`).

```tsx
import { Calendar } from "@coditas-ai/sunset-ui"

export default function CalendarMarkers() {
  return (
    <Calendar
      mode="single"
      defaultMonth={new Date(2026, 11, 1)}
      markers={{
        "2026-12-04": { tone: "destructive", label: "Room booked" },
        "2026-12-09": { tone: "destructive", label: "Room booked" },
        "2026-12-15": { label: "Reminder" },
      }}
      counts={{ "2026-12-07": 6, "2026-12-08": 3, "2026-12-10": 9 }}
    />
  )
}
```

## Markers on a calendar that only shows dates

Without a `mode` the days can't be picked, and `markers` and `counts` still show: a month of bookings to look at.

```tsx
import { Calendar } from "@coditas-ai/sunset-ui"

export default function CalendarMarkersDisplay() {
  return (
    <Calendar
      defaultMonth={new Date(2026, 11, 1)}
      markers={{
        "2026-12-04": { tone: "destructive", label: "Room booked" },
        "2026-12-11": { tone: "success", label: "Room free" },
        "2026-12-18": { label: "Reminder" },
      }}
      counts={{ "2026-12-07": 6, "2026-12-08": 3 }}
    />
  )
}
```

## Full width

`fill` makes the calendar take its container's width, the days growing to share it (28px at least): for a calendar in a side panel or a card.

```tsx
import { Calendar } from "@coditas-ai/sunset-ui"

export default function CalendarFill() {
  return <Calendar fill defaultMonth={new Date(2026, 11, 1)} />
}
```
