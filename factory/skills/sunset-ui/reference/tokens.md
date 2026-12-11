# Sunset tokens

The design tokens `@coditas-ai/sunset-ui` defines, generated from its stylesheet source. The same data is in `tokens.json` (W3C Design Tokens Format, 2025.10) next to this file.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render`, and don't target Sunset's internals from your CSS (its internal classes, `data-slot` attributes and DOM structure can change in any release).

## Using these variables

- Inside `SunsetProvider`, your own CSS may read Sunset's colour, font and radius variables (`--sunset-*`) with `var()`.
- Never set or override any `--sunset-*` or `--sn-*` variable.
- The `--sn-*` variables are internal: `styles.css` emits one only when a component uses it, and they may change without notice.
- The layout variables (`--sunset-space-*`, `--sunset-grid-gap`, `--sunset-sidebar-width-icon`, `--sunset-topbar-height`, `--sunset-card-padding*`, `--sunset-item-padding-x*`, `--sunset-card-blur`, `--sunset-ring-width`), the motion variables (`--sunset-duration-*`, `--sunset-ease-*`), the type scale (`--sunset-text-*`), elevation (`--sunset-elevation-*`), the stacking layers (`--sunset-z-*`) and `--sunset-card-fill-opacity` are public, with the colours, fonts and radius.

Light values are declared on `.sunset-root`, dark values on `.sunset-root[data-sunset-theme=dark]`. A token with no dark value is the same in both modes; a token that is a `var()` follows the mode.

## Palette (156)

The primitive layer: a ramp from 50 (lightest) to 950 for each hue, plus white and black. Every colour of the default theme is one of these steps, and its semantic colours below are `var()` references to them (`$value` aliases such as `{palette.blue.500}` in tokens.json). Read the semantic colours in your CSS, not the palette: a theme changes which step a semantic colour points to, never the steps.

| Token | CSS variable | Value |
|---|---|---|
| `palette.white` | `--sunset-palette-white` | `#FFFFFF` |
| `palette.black` | `--sunset-palette-black` | `#000000` |
| `palette.neutral.50` | `--sunset-palette-neutral-50` | `#F5F5F5` |
| `palette.neutral.100` | `--sunset-palette-neutral-100` | `#F2F2EF` |
| `palette.neutral.200` | `--sunset-palette-neutral-200` | `#EDEDED` |
| `palette.neutral.300` | `--sunset-palette-neutral-300` | `#C7C7C7` |
| `palette.neutral.400` | `--sunset-palette-neutral-400` | `#A3A3A3` |
| `palette.neutral.500` | `--sunset-palette-neutral-500` | `#7F7F7F` |
| `palette.neutral.600` | `--sunset-palette-neutral-600` | `#5D5D5D` |
| `palette.neutral.700` | `--sunset-palette-neutral-700` | `#3D3D3D` |
| `palette.neutral.800` | `--sunset-palette-neutral-800` | `#1F2023` |
| `palette.neutral.900` | `--sunset-palette-neutral-900` | `#171717` |
| `palette.neutral.950` | `--sunset-palette-neutral-950` | `#0A0A0A` |
| `palette.slate.50` | `--sunset-palette-slate-50` | `#FBF9FE` |
| `palette.slate.100` | `--sunset-palette-slate-100` | `#F6F4FA` |
| `palette.slate.200` | `--sunset-palette-slate-200` | `#EBE9EF` |
| `palette.slate.300` | `--sunset-palette-slate-300` | `#B2B4C4` |
| `palette.slate.400` | `--sunset-palette-slate-400` | `#758499` |
| `palette.slate.500` | `--sunset-palette-slate-500` | `#736A85` |
| `palette.slate.600` | `--sunset-palette-slate-600` | `#504F6A` |
| `palette.slate.700` | `--sunset-palette-slate-700` | `#2F354E` |
| `palette.slate.800` | `--sunset-palette-slate-800` | `#0F1D33` |
| `palette.slate.900` | `--sunset-palette-slate-900` | `#0F172A` |
| `palette.slate.950` | `--sunset-palette-slate-950` | `#070F1A` |
| `palette.red.50` | `--sunset-palette-red-50` | `#FFEFED` |
| `palette.red.100` | `--sunset-palette-red-100` | `#FED1CB` |
| `palette.red.200` | `--sunset-palette-red-200` | `#FFB0A7` |
| `palette.red.300` | `--sunset-palette-red-300` | `#FF8D80` |
| `palette.red.400` | `--sunset-palette-red-400` | `#FF7071` |
| `palette.red.500` | `--sunset-palette-red-500` | `#FF5C4A` |
| `palette.red.600` | `--sunset-palette-red-600` | `#B24034` |
| `palette.red.700` | `--sunset-palette-red-700` | `#90342B` |
| `palette.red.800` | `--sunset-palette-red-800` | `#6F2821` |
| `palette.red.900` | `--sunset-palette-red-900` | `#501D18` |
| `palette.red.950` | `--sunset-palette-red-950` | `#33120F` |
| `palette.orange.50` | `--sunset-palette-orange-50` | `#FFEDE5` |
| `palette.orange.100` | `--sunset-palette-orange-100` | `#FFD1BD` |
| `palette.orange.200` | `--sunset-palette-orange-200` | `#FEB495` |
| `palette.orange.300` | `--sunset-palette-orange-300` | `#FF9466` |
| `palette.orange.400` | `--sunset-palette-orange-400` | `#E87F53` |
| `palette.orange.500` | `--sunset-palette-orange-500` | `#D06941` |
| `palette.orange.600` | `--sunset-palette-orange-600` | `#BA552E` |
| `palette.orange.700` | `--sunset-palette-orange-700` | `#A3401A` |
| `palette.orange.800` | `--sunset-palette-orange-800` | `#813214` |
| `palette.orange.900` | `--sunset-palette-orange-900` | `#6D2A11` |
| `palette.orange.950` | `--sunset-palette-orange-950` | `#461A0A` |
| `palette.amber.50` | `--sunset-palette-amber-50` | `#FFF4E2` |
| `palette.amber.100` | `--sunset-palette-amber-100` | `#FEE5BC` |
| `palette.amber.200` | `--sunset-palette-amber-200` | `#FED084` |
| `palette.amber.300` | `--sunset-palette-amber-300` | `#EEA900` |
| `palette.amber.400` | `--sunset-palette-amber-400` | `#FB9500` |
| `palette.amber.500` | `--sunset-palette-amber-500` | `#B9752D` |
| `palette.amber.600` | `--sunset-palette-amber-600` | `#956433` |
| `palette.amber.700` | `--sunset-palette-amber-700` | `#7B5734` |
| `palette.amber.800` | `--sunset-palette-amber-800` | `#604934` |
| `palette.amber.900` | `--sunset-palette-amber-900` | `#4D3F33` |
| `palette.amber.950` | `--sunset-palette-amber-950` | `#33271C` |
| `palette.lime.50` | `--sunset-palette-lime-50` | `#FAFFC9` |
| `palette.lime.100` | `--sunset-palette-lime-100` | `#EDFF4A` |
| `palette.lime.200` | `--sunset-palette-lime-200` | `#D4E542` |
| `palette.lime.300` | `--sunset-palette-lime-300` | `#BCCB3B` |
| `palette.lime.400` | `--sunset-palette-lime-400` | `#A5B233` |
| `palette.lime.500` | `--sunset-palette-lime-500` | `#8E992C` |
| `palette.lime.600` | `--sunset-palette-lime-600` | `#767F25` |
| `palette.lime.700` | `--sunset-palette-lime-700` | `#5F661E` |
| `palette.lime.800` | `--sunset-palette-lime-800` | `#4D5318` |
| `palette.lime.900` | `--sunset-palette-lime-900` | `#414614` |
| `palette.lime.950` | `--sunset-palette-lime-950` | `#292C0B` |
| `palette.teal.50` | `--sunset-palette-teal-50` | `#E2F7F1` |
| `palette.teal.100` | `--sunset-palette-teal-100` | `#A7EBD9` |
| `palette.teal.200` | `--sunset-palette-teal-200` | `#5CDDC0` |
| `palette.teal.300` | `--sunset-palette-teal-300` | `#49D3A1` |
| `palette.teal.400` | `--sunset-palette-teal-400` | `#00C0B5` |
| `palette.teal.500` | `--sunset-palette-teal-500` | `#0BA192` |
| `palette.teal.600` | `--sunset-palette-teal-600` | `#0F8372` |
| `palette.teal.700` | `--sunset-palette-teal-700` | `#0F6655` |
| `palette.teal.800` | `--sunset-palette-teal-800` | `#0C5B4C` |
| `palette.teal.900` | `--sunset-palette-teal-900` | `#094E40` |
| `palette.teal.950` | `--sunset-palette-teal-950` | `#043128` |
| `palette.cyan.50` | `--sunset-palette-cyan-50` | `#EDFDFF` |
| `palette.cyan.100` | `--sunset-palette-cyan-100` | `#80F2FF` |
| `palette.cyan.200` | `--sunset-palette-cyan-200` | `#4AEDFF` |
| `palette.cyan.300` | `--sunset-palette-cyan-300` | `#00CEE7` |
| `palette.cyan.400` | `--sunset-palette-cyan-400` | `#22AEBF` |
| `palette.cyan.500` | `--sunset-palette-cyan-500` | `#2C8E99` |
| `palette.cyan.600` | `--sunset-palette-cyan-600` | `#277E88` |
| `palette.cyan.700` | `--sunset-palette-cyan-700` | `#236E77` |
| `palette.cyan.800` | `--sunset-palette-cyan-800` | `#1E5F66` |
| `palette.cyan.900` | `--sunset-palette-cyan-900` | `#17464C` |
| `palette.cyan.950` | `--sunset-palette-cyan-950` | `#0F2F33` |
| `palette.sky.50` | `--sunset-palette-sky-50` | `#EDF7FE` |
| `palette.sky.100` | `--sunset-palette-sky-100` | `#D4EDFE` |
| `palette.sky.200` | `--sunset-palette-sky-200` | `#B2DFFF` |
| `palette.sky.300` | `--sunset-palette-sky-300` | `#7CCAFF` |
| `palette.sky.400` | `--sunset-palette-sky-400` | `#00A5EF` |
| `palette.sky.500` | `--sunset-palette-sky-500` | `#1B90CE` |
| `palette.sky.600` | `--sunset-palette-sky-600` | `#2578A8` |
| `palette.sky.700` | `--sunset-palette-sky-700` | `#28668C` |
| `palette.sky.800` | `--sunset-palette-sky-800` | `#29536E` |
| `palette.sky.900` | `--sunset-palette-sky-900` | `#28465A` |
| `palette.sky.950` | `--sunset-palette-sky-950` | `#1F2B34` |
| `palette.blue.50` | `--sunset-palette-blue-50` | `#EDF4FF` |
| `palette.blue.100` | `--sunset-palette-blue-100` | `#CADFFF` |
| `palette.blue.200` | `--sunset-palette-blue-200` | `#A6C9FF` |
| `palette.blue.300` | `--sunset-palette-blue-300` | `#80B3FF` |
| `palette.blue.400` | `--sunset-palette-blue-400` | `#67A3FE` |
| `palette.blue.500` | `--sunset-palette-blue-500` | `#4A93FF` |
| `palette.blue.600` | `--sunset-palette-blue-600` | `#3467B2` |
| `palette.blue.700` | `--sunset-palette-blue-700` | `#2D5898` |
| `palette.blue.800` | `--sunset-palette-blue-800` | `#25497E` |
| `palette.blue.900` | `--sunset-palette-blue-900` | `#1E3B66` |
| `palette.blue.950` | `--sunset-palette-blue-950` | `#162C4C` |
| `palette.indigo.50` | `--sunset-palette-indigo-50` | `#F3F4FF` |
| `palette.indigo.100` | `--sunset-palette-indigo-100` | `#E3E7FE` |
| `palette.indigo.200` | `--sunset-palette-indigo-200` | `#CFD5FF` |
| `palette.indigo.300` | `--sunset-palette-indigo-300` | `#B2BBFF` |
| `palette.indigo.400` | `--sunset-palette-indigo-400` | `#8C94FE` |
| `palette.indigo.500` | `--sunset-palette-indigo-500` | `#7071FE` |
| `palette.indigo.600` | `--sunset-palette-indigo-600` | `#5C4AFF` |
| `palette.indigo.700` | `--sunset-palette-indigo-700` | `#4D40D7` |
| `palette.indigo.800` | `--sunset-palette-indigo-800` | `#3F36AF` |
| `palette.indigo.900` | `--sunset-palette-indigo-900` | `#352E93` |
| `palette.indigo.950` | `--sunset-palette-indigo-950` | `#201F5B` |
| `palette.violet.50` | `--sunset-palette-violet-50` | `#EFEDFF` |
| `palette.violet.100` | `--sunset-palette-violet-100` | `#DBD7FF` |
| `palette.violet.200` | `--sunset-palette-violet-200` | `#C6C0FE` |
| `palette.violet.300` | `--sunset-palette-violet-300` | `#B1A9FF` |
| `palette.violet.400` | `--sunset-palette-violet-400` | `#9D92FF` |
| `palette.violet.500` | `--sunset-palette-violet-500` | `#8D80FF` |
| `palette.violet.600` | `--sunset-palette-violet-600` | `#6A63B9` |
| `palette.violet.700` | `--sunset-palette-violet-700` | `#5A559A` |
| `palette.violet.800` | `--sunset-palette-violet-800` | `#4A477A` |
| `palette.violet.900` | `--sunset-palette-violet-900` | `#3F3D63` |
| `palette.violet.950` | `--sunset-palette-violet-950` | `#282837` |
| `palette.fuchsia.50` | `--sunset-palette-fuchsia-50` | `#FBEAFB` |
| `palette.fuchsia.100` | `--sunset-palette-fuchsia-100` | `#F8D2F7` |
| `palette.fuchsia.200` | `--sunset-palette-fuchsia-200` | `#F4B9F2` |
| `palette.fuchsia.300` | `--sunset-palette-fuchsia-300` | `#F0A0EC` |
| `palette.fuchsia.400` | `--sunset-palette-fuchsia-400` | `#ED66E5` |
| `palette.fuchsia.500` | `--sunset-palette-fuchsia-500` | `#E068D8` |
| `palette.fuchsia.600` | `--sunset-palette-fuchsia-600` | `#BC48B5` |
| `palette.fuchsia.700` | `--sunset-palette-fuchsia-700` | `#982693` |
| `palette.fuchsia.800` | `--sunset-palette-fuchsia-800` | `#7B1E77` |
| `palette.fuchsia.900` | `--sunset-palette-fuchsia-900` | `#691A65` |
| `palette.fuchsia.950` | `--sunset-palette-fuchsia-950` | `#430F41` |
| `palette.pink.50` | `--sunset-palette-pink-50` | `#FFF1F6` |
| `palette.pink.100` | `--sunset-palette-pink-100` | `#FFD6E7` |
| `palette.pink.200` | `--sunset-palette-pink-200` | `#FFC9DF` |
| `palette.pink.300` | `--sunset-palette-pink-300` | `#FFB8D5` |
| `palette.pink.400` | `--sunset-palette-pink-400` | `#F18FB7` |
| `palette.pink.500` | `--sunset-palette-pink-500` | `#E26498` |
| `palette.pink.600` | `--sunset-palette-pink-600` | `#D02F78` |
| `palette.pink.700` | `--sunset-palette-pink-700` | `#AD2B67` |
| `palette.pink.800` | `--sunset-palette-pink-800` | `#8B2656` |
| `palette.pink.900` | `--sunset-palette-pink-900` | `#6B2045` |
| `palette.pink.950` | `--sunset-palette-pink-950` | `#4D1A33` |

## Base colours (81)

| Token | CSS variable | Light | Dark |
|---|---|---|---|
| `color.background` | `--sunset-background` | `var(--sunset-palette-neutral-100)` | `var(--sunset-palette-slate-950)` |
| `color.foreground` | `--sunset-foreground` | `var(--sunset-palette-neutral-900)` | `var(--sunset-palette-neutral-50)` |
| `color.card` | `--sunset-card` | `var(--sunset-palette-white)` | `var(--sunset-palette-slate-800)` |
| `color.card-foreground` | `--sunset-card-foreground` | `var(--sunset-palette-neutral-900)` | `var(--sunset-palette-neutral-50)` |
| `color.popover` | `--sunset-popover` | `var(--sunset-palette-white)` | `var(--sunset-palette-slate-800)` |
| `color.popover-foreground` | `--sunset-popover-foreground` | `var(--sunset-palette-neutral-900)` | `var(--sunset-palette-neutral-50)` |
| `color.primary` | `--sunset-primary` | `var(--sunset-palette-blue-500)` | `var(--sunset-palette-blue-500)` |
| `color.primary-foreground` | `--sunset-primary-foreground` | `var(--sunset-palette-white)` | `var(--sunset-palette-white)` |
| `color.primary-text-aa` | `--sunset-primary-text-aa` | `var(--sunset-palette-blue-700)` | `var(--sunset-palette-blue-300)` |
| `color.primary-foreground-aa` | `--sunset-primary-foreground-aa` | `var(--sunset-palette-slate-950)` | `var(--sunset-palette-slate-950)` |
| `color.secondary` | `--sunset-secondary` | `var(--sunset-palette-blue-50)` | `var(--sunset-palette-blue-950)` |
| `color.secondary-foreground` | `--sunset-secondary-foreground` | `var(--sunset-palette-neutral-900)` | `var(--sunset-palette-neutral-50)` |
| `color.muted` | `--sunset-muted` | `var(--sunset-palette-neutral-50)` | `var(--sunset-palette-blue-950)` |
| `color.muted-foreground` | `--sunset-muted-foreground` | `var(--sunset-palette-slate-500)` | `color-mix(in oklab, var(--sunset-foreground) 68%, transparent)` |
| `color.accent` | `--sunset-accent` | `var(--sunset-palette-blue-50)` | `var(--sunset-palette-blue-950)` |
| `color.accent-foreground` | `--sunset-accent-foreground` | `var(--sunset-palette-neutral-900)` | `var(--sunset-palette-neutral-50)` |
| `color.destructive` | `--sunset-destructive` | `var(--sunset-palette-red-600)` | `var(--sunset-palette-red-300)` |
| `color.border` | `--sunset-border` | `var(--sunset-palette-slate-200)` | `var(--sunset-palette-blue-950)` |
| `color.border-strong` | `--sunset-border-strong` | `var(--sunset-palette-slate-400)` | `var(--sunset-palette-blue-900)` |
| `color.input` | `--sunset-input` | `var(--sunset-palette-slate-400)` | `var(--sunset-palette-slate-400)` |
| `color.ring` | `--sunset-ring` | `var(--sunset-palette-blue-600)` | `var(--sunset-palette-blue-300)` |
| `color.highlight` | `--sunset-highlight` | `var(--sunset-palette-blue-500)` | `var(--sunset-palette-blue-500)` |
| `color.destructive-subtle` | `--sunset-destructive-subtle` | `var(--sunset-palette-red-50)` | `var(--sunset-palette-red-950)` |
| `color.status-success` | `--sunset-status-success` | `var(--sunset-palette-cyan-800)` | `var(--sunset-palette-cyan-200)` |
| `color.status-success-foreground` | `--sunset-status-success-foreground` | `var(--sunset-palette-white)` | `var(--sunset-palette-neutral-900)` |
| `color.status-success-subtle` | `--sunset-status-success-subtle` | `var(--sunset-palette-cyan-50)` | `var(--sunset-palette-cyan-950)` |
| `color.status-success-subtle-foreground` | `--sunset-status-success-subtle-foreground` | `var(--sunset-palette-cyan-800)` | `var(--sunset-palette-cyan-100)` |
| `color.status-warning` | `--sunset-status-warning` | `var(--sunset-palette-pink-600)` | `var(--sunset-palette-pink-300)` |
| `color.status-warning-foreground` | `--sunset-status-warning-foreground` | `var(--sunset-palette-white)` | `var(--sunset-palette-neutral-900)` |
| `color.status-warning-subtle` | `--sunset-status-warning-subtle` | `var(--sunset-palette-pink-100)` | `var(--sunset-palette-pink-950)` |
| `color.status-warning-subtle-foreground` | `--sunset-status-warning-subtle-foreground` | `var(--sunset-palette-neutral-900)` | `var(--sunset-palette-pink-200)` |
| `color.status-info` | `--sunset-status-info` | `var(--sunset-palette-blue-600)` | `var(--sunset-palette-blue-300)` |
| `color.status-info-foreground` | `--sunset-status-info-foreground` | `var(--sunset-palette-white)` | `var(--sunset-palette-neutral-900)` |
| `color.status-info-subtle` | `--sunset-status-info-subtle` | `var(--sunset-palette-blue-50)` | `var(--sunset-palette-blue-950)` |
| `color.status-info-subtle-foreground` | `--sunset-status-info-subtle-foreground` | `var(--sunset-palette-blue-600)` | `var(--sunset-palette-blue-300)` |
| `color.card-deep` | `--sunset-card-deep` | `var(--sunset-palette-neutral-50)` | `var(--sunset-palette-slate-800)` |
| `color.assistant-user-bubble` | `--sunset-assistant-user-bubble` | `var(--sunset-palette-neutral-900)` | `var(--sunset-palette-neutral-50)` |
| `color.assistant-user-bubble-foreground` | `--sunset-assistant-user-bubble-foreground` | `var(--sunset-palette-white)` | `var(--sunset-palette-neutral-900)` |
| `color.chart-1` | `--sunset-chart-1` | `var(--sunset-palette-blue-500)` | `var(--sunset-palette-blue-500)` |
| `color.chart-2` | `--sunset-chart-2` | `var(--sunset-palette-red-500)` | `var(--sunset-palette-red-500)` |
| `color.chart-3` | `--sunset-chart-3` | `var(--sunset-palette-indigo-600)` | `var(--sunset-palette-violet-500)` |
| `color.chart-4` | `--sunset-chart-4` | `var(--sunset-palette-lime-500)` | `var(--sunset-palette-lime-100)` |
| `color.chart-5` | `--sunset-chart-5` | `var(--sunset-palette-cyan-500)` | `var(--sunset-palette-cyan-200)` |
| `color.sidebar` | `--sunset-sidebar` | `var(--sunset-palette-white)` | `var(--sunset-palette-slate-950)` |
| `color.sidebar-foreground` | `--sunset-sidebar-foreground` | `var(--sunset-palette-neutral-900)` | `var(--sunset-palette-neutral-50)` |
| `color.sidebar-primary` | `--sunset-sidebar-primary` | `var(--sunset-palette-blue-500)` | `var(--sunset-palette-blue-500)` |
| `color.sidebar-primary-foreground` | `--sunset-sidebar-primary-foreground` | `var(--sunset-palette-white)` | `var(--sunset-palette-white)` |
| `color.sidebar-accent` | `--sunset-sidebar-accent` | `var(--sunset-palette-neutral-200)` | `var(--sunset-palette-blue-950)` |
| `color.sidebar-accent-foreground` | `--sunset-sidebar-accent-foreground` | `var(--sunset-palette-neutral-900)` | `var(--sunset-palette-neutral-50)` |
| `color.sidebar-border` | `--sunset-sidebar-border` | `var(--sunset-palette-slate-200)` | `var(--sunset-palette-blue-950)` |
| `color.sidebar-ring` | `--sunset-sidebar-ring` | `var(--sunset-palette-blue-600)` | `var(--sunset-palette-blue-300)` |
| `color.sidebar-rail-active` | `--sunset-sidebar-rail-active` | `var(--sunset-palette-blue-500)` | `var(--sunset-palette-blue-500)` |
| `color.sidebar-rail-active-foreground` | `--sunset-sidebar-rail-active-foreground` | `var(--sunset-palette-white)` | `var(--sunset-palette-white)` |
| `color.field-border-aa` | `--sunset-field-border-aa` | `var(--sunset-palette-slate-400)` | `var(--sunset-palette-slate-400)` |
| `color.input-aa` | `--sunset-input-aa` | `var(--sunset-palette-slate-400)` | `var(--sunset-palette-slate-400)` |
| `color.switch-thumb` | `--sunset-switch-thumb` | `var(--sunset-palette-white)` | `var(--sunset-foreground)` |
| `color.switch-thumb-checked` | `--sunset-switch-thumb-checked` | `var(--sunset-palette-white)` | `var(--sunset-primary-foreground)` |
| `color.badge-violet` | `--sunset-badge-violet` | `var(--sunset-palette-violet-50)` | `var(--sunset-palette-violet-400)` |
| `color.badge-violet-foreground` | `--sunset-badge-violet-foreground` | `var(--sunset-palette-indigo-600)` | `var(--sunset-palette-neutral-900)` |
| `color.badge-gold` | `--sunset-badge-gold` | `var(--sunset-palette-lime-50)` | `var(--sunset-palette-lime-100)` |
| `color.badge-gold-foreground` | `--sunset-badge-gold-foreground` | `var(--sunset-palette-lime-700)` | `var(--sunset-palette-neutral-900)` |
| `color.badge-orange` | `--sunset-badge-orange` | `var(--sunset-palette-orange-50)` | `var(--sunset-palette-orange-300)` |
| `color.badge-orange-foreground` | `--sunset-badge-orange-foreground` | `var(--sunset-palette-orange-700)` | `var(--sunset-palette-neutral-900)` |
| `color.badge-teal` | `--sunset-badge-teal` | `var(--sunset-palette-teal-50)` | `var(--sunset-palette-teal-200)` |
| `color.badge-teal-foreground` | `--sunset-badge-teal-foreground` | `var(--sunset-palette-teal-700)` | `var(--sunset-palette-neutral-900)` |
| `color.badge-pink` | `--sunset-badge-pink` | `var(--sunset-palette-fuchsia-50)` | `var(--sunset-palette-fuchsia-300)` |
| `color.badge-pink-foreground` | `--sunset-badge-pink-foreground` | `var(--sunset-palette-fuchsia-700)` | `var(--sunset-palette-neutral-900)` |
| `color.on-dark-foreground` | `--sunset-on-dark-foreground` | `var(--sunset-palette-neutral-50)` | same |
| `color.on-dark-muted-foreground` | `--sunset-on-dark-muted-foreground` | `var(--sunset-palette-neutral-400)` | same |
| `color.shadow` | `--sunset-shadow` | `var(--sunset-palette-slate-900)` | same |
| `color.gradient-auth-pane` | `--sunset-gradient-auth-pane` | `color-mix(in oklab, var(--sunset-palette-white) 4%, transparent)` | same |
| `color.auth-wall` | `--sunset-auth-wall` | `var(--sunset-palette-neutral-800)` | `var(--sunset-palette-neutral-800)` |
| `color.gradient-beam-1` | `--sunset-gradient-beam-1` | `var(--sunset-palette-fuchsia-400)` | same |
| `color.gradient-beam-2` | `--sunset-gradient-beam-2` | `var(--sunset-palette-cyan-300)` | same |
| `color.gradient-beam-3` | `--sunset-gradient-beam-3` | `var(--sunset-palette-amber-300)` | same |
| `color.gradient-beam-ocean-1` | `--sunset-gradient-beam-ocean-1` | `var(--sunset-palette-teal-400)` | same |
| `color.gradient-beam-ocean-2` | `--sunset-gradient-beam-ocean-2` | `var(--sunset-palette-sky-400)` | same |
| `color.gradient-beam-ocean-3` | `--sunset-gradient-beam-ocean-3` | `var(--sunset-palette-teal-300)` | same |
| `color.gradient-beam-sunset-1` | `--sunset-gradient-beam-sunset-1` | `var(--sunset-palette-red-400)` | same |
| `color.gradient-beam-sunset-2` | `--sunset-gradient-beam-sunset-2` | `var(--sunset-palette-amber-400)` | same |
| `color.gradient-beam-sunset-3` | `--sunset-gradient-beam-sunset-3` | `var(--sunset-palette-fuchsia-500)` | same |

## Derived colours (30)

| Token | CSS variable | Light | Dark |
|---|---|---|---|
| `derived.primary-text` | `--sunset-primary-text` | `var(--sunset-primary)` | `var(--sunset-primary)` |
| `derived.field` | `--sunset-field` | `transparent` | `color-mix(in oklab, var(--sunset-input) 30%, transparent)` |
| `derived.field-subtle` | `--sunset-field-subtle` | `transparent` | `color-mix(in oklab, var(--sunset-input) 20%, transparent)` |
| `derived.field-raised` | `--sunset-field-raised` | `var(--sunset-background)` | `color-mix(in oklab, var(--sunset-input) 30%, transparent)` |
| `derived.field-hover` | `--sunset-field-hover` | `var(--sunset-muted)` | `color-mix(in oklab, var(--sunset-input) 50%, transparent)` |
| `derived.field-hover-subtle` | `--sunset-field-hover-subtle` | `transparent` | `color-mix(in oklab, var(--sunset-input) 50%, transparent)` |
| `derived.field-disabled` | `--sunset-field-disabled` | `color-mix(in oklab, var(--sunset-input) 50%, transparent)` | `color-mix(in oklab, var(--sunset-input) 80%, transparent)` |
| `derived.field-border` | `--sunset-field-border` | `color-mix(in oklab, var(--sunset-field-border-aa) 45%, transparent)` | `color-mix(in oklab, var(--sunset-field-border-aa) 45%, transparent)` |
| `derived.ghost-hover` | `--sunset-ghost-hover` | `var(--sunset-muted)` | `color-mix(in oklab, var(--sunset-muted) 50%, transparent)` |
| `derived.invalid-border` | `--sunset-invalid-border` | `var(--sunset-destructive)` | `color-mix(in oklab, var(--sunset-destructive) 50%, transparent)` |
| `derived.destructive-ring` | `--sunset-destructive-ring` | `color-mix(in oklab, var(--sunset-destructive) 20%, transparent)` | `color-mix(in oklab, var(--sunset-destructive) 40%, transparent)` |
| `derived.destructive-soft` | `--sunset-destructive-soft` | `var(--sunset-destructive-subtle)` | `var(--sunset-destructive-subtle)` |
| `derived.destructive-soft-hover` | `--sunset-destructive-soft-hover` | `color-mix(in oklab, var(--sunset-destructive) 20%, transparent)` | `color-mix(in oklab, var(--sunset-destructive) 30%, transparent)` |
| `derived.tab-foreground` | `--sunset-tab-foreground` | `color-mix(in oklab, var(--sunset-foreground) 64%, transparent)` | `var(--sunset-muted-foreground)` |
| `derived.tab-active-border` | `--sunset-tab-active-border` | `transparent` | `var(--sunset-input)` |
| `derived.choice-checked` | `--sunset-choice-checked` | `color-mix(in oklab, var(--sunset-primary) 5%, transparent)` | `color-mix(in oklab, var(--sunset-primary) 10%, transparent)` |
| `derived.choice-checked-border` | `--sunset-choice-checked-border` | `color-mix(in oklab, var(--sunset-primary) 30%, transparent)` | `color-mix(in oklab, var(--sunset-primary) 20%, transparent)` |
| `derived.switch-track` | `--sunset-switch-track` | `var(--sunset-input)` | `color-mix(in oklab, var(--sunset-input) 80%, transparent)` |
| `derived.kbd-in-tooltip` | `--sunset-kbd-in-tooltip` | `color-mix(in oklab, var(--sunset-background) 20%, transparent)` | `color-mix(in oklab, var(--sunset-background) 10%, transparent)` |
| `derived.badge-secondary` | `--sunset-badge-secondary` | `var(--sunset-accent)` | `var(--sunset-palette-slate-200)` |
| `derived.badge-secondary-foreground` | `--sunset-badge-secondary-foreground` | `var(--sunset-secondary-foreground)` | `var(--sunset-palette-neutral-900)` |
| `derived.badge-destructive` | `--sunset-badge-destructive` | `var(--sunset-destructive-soft)` | `var(--sunset-destructive)` |
| `derived.badge-destructive-foreground` | `--sunset-badge-destructive-foreground` | `var(--sunset-destructive)` | `var(--sunset-palette-black)` |
| `derived.badge-success` | `--sunset-badge-success` | `var(--sunset-status-success-subtle)` | `var(--sunset-status-success)` |
| `derived.badge-success-foreground` | `--sunset-badge-success-foreground` | `var(--sunset-status-success-subtle-foreground)` | `var(--sunset-status-success-foreground)` |
| `derived.badge-warning` | `--sunset-badge-warning` | `var(--sunset-status-warning-subtle)` | `var(--sunset-status-warning)` |
| `derived.badge-warning-foreground` | `--sunset-badge-warning-foreground` | `var(--sunset-status-warning-subtle-foreground)` | `var(--sunset-status-warning-foreground)` |
| `derived.badge-info` | `--sunset-badge-info` | `var(--sunset-status-info-subtle)` | `var(--sunset-status-info)` |
| `derived.badge-info-foreground` | `--sunset-badge-info-foreground` | `var(--sunset-status-info-subtle-foreground)` | `var(--sunset-status-info-foreground)` |
| `derived.card-fill` | `--sunset-card-fill` | `var(--sunset-card)` | same |

Status colours: `status-success`, `status-warning` and `status-info` are the solid colours for a state (with `-foreground` on top of them), and `status-*-subtle` with `-subtle-foreground` are the tinted versions for a background. Use them for a state in your own CSS; `destructive` is the fourth state. `border-strong` is a darker line than `border`, for a divider that must stand out.

## Fonts

| Token | CSS variable | Value |
|---|---|---|
| `font.inter` | `--sunset-font-inter` | `"Sunset Inter", -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif` |
| `font.urbanist` | `--sunset-font-urbanist` | `"Sunset Urbanist", var(--sunset-font-inter)` |
| `font.heading` | `--sunset-font-heading` | `var(--sunset-font-urbanist)` |
| `font.geist-mono` | `--sunset-font-geist-mono` | `"Sunset Geist Mono", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, "Liberation Mono", "Courier New", monospace` |

## Radius

Seven steps, each a multiple of 4 (a pill is `9999px`). `radius.base` (`--sunset-radius`) is the `lg` step. Three more are for one family each: `radius.sidebar` for the sidebar's rows and account card, `radius.sidebar-item` for its sub-items, and `radius.card` for Card, StatCard, PageHeader and TopBar. A theme sets all of them.

| Token | CSS variable | Value |
|---|---|---|
| `radius.base` | `--sunset-radius` | `12px` |
| `radius.sm` | `--sunset-radius-sm` | `4px` |
| `radius.md` | `--sunset-radius-md` | `8px` |
| `radius.lg` | `--sunset-radius-lg` | `12px` |
| `radius.xl` | `--sunset-radius-xl` | `16px` |
| `radius.2xl` | `--sunset-radius-2xl` | `20px` |
| `radius.3xl` | `--sunset-radius-3xl` | `24px` |
| `radius.4xl` | `--sunset-radius-4xl` | `28px` |
| `radius.sidebar` | `--sunset-radius-sidebar` | `16px` |
| `radius.sidebar-item` | `--sunset-radius-sidebar-item` | `12px` |
| `radius.card` | `--sunset-radius-card` | `24px` |

## Themes

A theme sets only colours, typefaces, gradients and radius; spacing, motion, icons and components stay Sunset's. Import one theme file after `styles.css`; the default theme is part of `styles.css`. Gradients are listed under "Not expressible as DTCG tokens" below.

| Theme | Modes | Import | Look |
|---|---|---|---|
| `default` | light, dark | `@coditas-ai/sunset-ui/styles.css (included)` | The Coditas palette: Primary Blue on warm light grey, ink text, Inter and Urbanist, 12px corners. |
| `lime` | light | `@coditas-ai/sunset-ui/themes/lime.css` | Lime and deep green on white cards, Sunset's fonts, 24px cards (Dashboard A and B). |
| `outfit` | light | `@coditas-ai/sunset-ui/themes/outfit.css` | Bright blue on soft blue-grey, the Outfit typeface, 28px cards and 16px controls (Dashboard skin 2). |
| `violet` | light | `@coditas-ai/sunset-ui/themes/violet.css` | Electric violet on lavender, Sunset's fonts, 8px fields and 24px cards (Login A). |

## Layout

The spacing scale `Stack` and `Grid` take their gap from (`gap={4}` is `layout.space-4`) (and the gap `Grid` uses). They are the same in light and dark.

| Token | CSS variable | Value |
|---|---|---|
| `layout.space-1` | `--sunset-space-1` | `0.25rem` |
| `layout.space-2` | `--sunset-space-2` | `0.5rem` |
| `layout.space-3` | `--sunset-space-3` | `0.75rem` |
| `layout.space-4` | `--sunset-space-4` | `1rem` |
| `layout.space-6` | `--sunset-space-6` | `1.5rem` |
| `layout.space-8` | `--sunset-space-8` | `2rem` |
| `layout.space-12` | `--sunset-space-12` | `3rem` |
| `layout.grid-gap` | `--sunset-grid-gap` | `0.75rem` |
| `layout.sidebar-width-icon` | `--sunset-sidebar-width-icon` | `3.5rem` |
| `layout.topbar-height` | `--sunset-topbar-height` | `4.375rem` |
| `layout.card-padding` | `--sunset-card-padding` | `1.5rem` |
| `layout.card-padding-sm` | `--sunset-card-padding-sm` | `1rem` |
| `layout.item-padding-x` | `--sunset-item-padding-x` | `0.75rem` |
| `layout.item-padding-x-xs` | `--sunset-item-padding-x-xs` | `0.625rem` |
| `layout.card-blur` | `--sunset-card-blur` | `12px` |
| `layout.ring-width` | `--sunset-ring-width` | `3px` |

Content gap: every gap between blocks in the page content area is `layout.space-3` (`--sunset-space-3`, 12px), both ways: card to card in a row, row to row, a header card to the KPI row, and the content area's edge to the first card. `Grid`, `StatCardRow`, a row `Stack` of cards, `Page`, `Section` and `SidebarInset` use it already: never set your own gap. Inside a card, its own padding applies.

## Motion

Three durations and two easings, the same in light and dark. Sunset's own transitions and animations use them where the value matched exactly; every Sunset animation stops under `prefers-reduced-motion: reduce`.

| Token | CSS variable | Value |
|---|---|---|
| `motion.duration-fast` | `--sunset-duration-fast` | `120ms` |
| `motion.duration-base` | `--sunset-duration-base` | `200ms` |
| `motion.duration-slow` | `--sunset-duration-slow` | `320ms` |
| `motion.ease-standard` | `--sunset-ease-standard` | `cubic-bezier(0.25, 0.1, 0.25, 1)` |
| `motion.ease-emphasised` | `--sunset-ease-emphasised` | `cubic-bezier(0.2, 0.8, 0.2, 1)` |
| `motion.duration-voice-pulse` | `--sunset-duration-voice-pulse` | `1600ms` |
| `motion.duration-voice-wave` | `--sunset-duration-voice-wave` | `900ms` |

## Type scale

Ten roles. `sn:text-<role>` sets all four values; your own CSS reads `--sunset-text-<role>` (size), `--sunset-text-<role>--line-height`, `--sunset-text-<role>--font-weight` and `--sunset-text-<role>--letter-spacing`. display and h1–h4 are in the heading font, code in the mono font, the rest in the body font. Sunset's own titles use them: PageHeader h1, CardTitle h2 (`size="sm"`: h4), DialogTitle and SheetTitle h3, a Section's title h4.

| Token | CSS variable | Size / line height, weight, letter spacing |
|---|---|---|
| `typography.display` | `--sunset-text-display` | `2.25rem / 1.2, 700, -0.02em` |
| `typography.h1` | `--sunset-text-h1` | `1.75rem / 1.2, 700, -0.01em` |
| `typography.h2` | `--sunset-text-h2` | `1.5rem / calc(2 / 1.5), 700, -0.01em` |
| `typography.h3` | `--sunset-text-h3` | `1.125rem / calc(1.75 / 1.125), 600, -0.01em` |
| `typography.h4` | `--sunset-text-h4` | `1rem / calc(1.5 / 1), 600, -0.01em` |
| `typography.body-lg` | `--sunset-text-body-lg` | `1rem / calc(1.5 / 1), 400, 0em` |
| `typography.body` | `--sunset-text-body` | `0.875rem / calc(1.25 / 0.875), 400, 0em` |
| `typography.body-sm` | `--sunset-text-body-sm` | `0.75rem / calc(1 / 0.75), 400, 0em` |
| `typography.caption` | `--sunset-text-caption` | `0.6875rem / calc(1 / 0.6875), 400, 0em` |
| `typography.code` | `--sunset-text-code` | `0.8125rem / calc(1.25 / 0.8125), 400, 0em` |

## Elevation

How far a surface sits above the page, as a box-shadow. 0 is flat; 1 a control's own lift (Slider's thumb); 2 popovers, menus, Select, Combobox and tooltips; 3 submenus and Sheet; 4 the chart tooltip. Read `var(--sunset-elevation-<n>)` for your own raised surface. Same in light and dark.

| Token | CSS variable | Value |
|---|---|---|
| `elevation.0` | `--sunset-elevation-0` | `none` |
| `elevation.1` | `--sunset-elevation-1` | `0 1px 3px 0 color-mix(in oklab, var(--sunset-palette-black) 10%, transparent), 0 1px 2px -1px color-mix(in oklab, var(--sunset-palette-black) 10%, transparent)` |
| `elevation.2` | `--sunset-elevation-2` | `0 4px 6px -1px color-mix(in oklab, var(--sunset-palette-black) 10%, transparent), 0 2px 4px -2px color-mix(in oklab, var(--sunset-palette-black) 10%, transparent)` |
| `elevation.3` | `--sunset-elevation-3` | `0 10px 15px -3px color-mix(in oklab, var(--sunset-palette-black) 10%, transparent), 0 4px 6px -4px color-mix(in oklab, var(--sunset-palette-black) 10%, transparent)` |
| `elevation.4` | `--sunset-elevation-4` | `0 20px 25px -5px color-mix(in oklab, var(--sunset-palette-black) 10%, transparent), 0 8px 10px -6px color-mix(in oklab, var(--sunset-palette-black) 10%, transparent)` |

## Stacking layers

Sunset's overlays all sit at 50 and stack among themselves in the order they open; a sticky TopBar and the Sidebar sit at 10. An app's own modal goes above every Sunset layer with `z-index: calc(var(--sunset-z-tooltip) + 1)`. Outside a SunsetProvider (a legacy modal at the end of `body`), load `tokens.css` for the same values on `:root`. Inside one component, the order of its own parts is local to that component and stays a plain number.

| Token | CSS variable | Value |
|---|---|---|
| `zIndex.sticky` | `--sunset-z-sticky` | `10` |
| `zIndex.dropdown` | `--sunset-z-dropdown` | `50` |
| `zIndex.popover` | `--sunset-z-popover` | `50` |
| `zIndex.modal` | `--sunset-z-modal` | `50` |
| `zIndex.tooltip` | `--sunset-z-tooltip` | `50` |

## Opacity

How opaque the card fill (`derived.card-fill`) is over the page: frosted in light, solid in dark. Content outside a card that should match a card's colour draws `--sunset-card-fill` at this opacity.

| Token | CSS variable | Light | Dark |
|---|---|---|---|
| `opacity.card-fill-opacity` | `--sunset-card-fill-opacity` | `70%` | `100%` |

## Tailwind variables (`--sn-*`): internal

Internal: emitted on `:root, :host` by `styles.css` only when a component uses them, and they may change without notice. Not for use in your own CSS. `sn.spacing` is one of these; the public spacing scale is `layout.space-*`.

| Token | CSS variable | Value | DTCG type | Status |
|---|---|---|---|---|
| `sn.color-black` | `--sn-color-black` | `#000` | color | internal |
| `sn.color-white` | `--sn-color-white` | `#fff` | color | internal |
| `sn.spacing` | `--sn-spacing` | `0.25rem` | dimension | internal |
| `sn.container-xs` | `--sn-container-xs` | `20rem` | dimension | internal |
| `sn.container-sm` | `--sn-container-sm` | `24rem` | dimension | internal |
| `sn.container-lg` | `--sn-container-lg` | `32rem` | dimension | internal |
| `sn.container-xl` | `--sn-container-xl` | `36rem` | dimension | internal |
| `sn.container-3xl` | `--sn-container-3xl` | `48rem` | dimension | internal |
| `sn.container-5xl` | `--sn-container-5xl` | `64rem` | dimension | internal |
| `sn.container-7xl` | `--sn-container-7xl` | `80rem` | dimension | internal |
| `sn.text-xl` | `--sn-text-xl` | `1.25rem` | dimension | internal |
| `sn.font-weight-normal` | `--sn-font-weight-normal` | `400` | fontWeight | internal |
| `sn.font-weight-medium` | `--sn-font-weight-medium` | `500` | fontWeight | internal |
| `sn.font-weight-semibold` | `--sn-font-weight-semibold` | `600` | fontWeight | internal |
| `sn.font-weight-bold` | `--sn-font-weight-bold` | `700` | fontWeight | internal |
| `sn.leading-tight` | `--sn-leading-tight` | `1.25` | number | internal |
| `sn.leading-snug` | `--sn-leading-snug` | `1.375` | number | internal |
| `sn.leading-normal` | `--sn-leading-normal` | `1.5` | number | internal |
| `sn.leading-relaxed` | `--sn-leading-relaxed` | `1.625` | number | internal |
| `sn.ease-out` | `--sn-ease-out` | `cubic-bezier(0, 0, 0.2, 1)` | cubicBezier | internal |
| `sn.ease-in-out` | `--sn-ease-in-out` | `cubic-bezier(0.4, 0, 0.2, 1)` | cubicBezier | internal |
| `sn.blur-xs` | `--sn-blur-xs` | `4px` | dimension | internal |
| `sn.default-transition-duration` | `--sn-default-transition-duration` | `150ms` | duration | internal |
| `sn.default-transition-timing-function` | `--sn-default-transition-timing-function` | `cubic-bezier(0.4, 0, 0.2, 1)` | cubicBezier | internal |

## Not expressible as DTCG tokens

Kept here, and in `tokens.json` under the root `$extensions` `cssOnly`, so nothing is dropped.

| CSS variable | Value | Status | Why |
|---|---|---|---|
| `--sunset-gradient-wordmark` | `linear-gradient(100deg, color-mix(in srgb, var(--sunset-primary-foreground) 62%, transparent) 38%, var(--sunset-primary-foreground) 50%, color-mix(in srgb, var(--sunset-primary-foreground) 62%, transparent) 62%)` | — | a CSS gradient (a theme sets it); DTCG's gradient type has no geometry |
| `--sunset-gradient-auth-mesh` | `radial-gradient(ellipse 55% 50% at 78% 14%, rgba(238, 150, 214, 0.6), transparent 70%), radial-gradient(ellipse 55% 50% at 12% 22%, rgba(170, 140, 240, 0.5), transparent 70%), radial-gradient(ellipse 55% 50% at 88% 60%, rgba(255, 150, 110, 0.5), transparent 70%), radial-gradient(ellipse 55% 50% at 18% 80%, rgba(255, 190, 80, 0.45), transparent 70%)` | — | a CSS gradient (a theme sets it); DTCG's gradient type has no geometry |
| `--sunset-gradient-primary` | `linear-gradient(var(--sunset-primary), var(--sunset-primary))` | — | a CSS gradient (a theme sets it); DTCG's gradient type has no geometry |
| `--sunset-gradient-primary-hover` | `linear-gradient(color-mix(in oklab, white 14%, transparent), color-mix(in oklab, white 14%, transparent)), var(--sunset-gradient-primary)` | — | a CSS gradient (a theme sets it); DTCG's gradient type has no geometry |
| `--sunset-avatar-ring-blend` | `darken (dark: lighten)` | internal | a blend-mode keyword; DTCG has no type for it |
| `--sn-text-xl--line-height` | `calc(1.75 / 1.25)` | internal | a calc() expression, kept as written |
| `--sn-tracking-tight` | `-0.025em` | internal | an em length; DTCG dimensions are px or rem only |
| `--sn-tracking-widest` | `0.1em` | internal | an em length; DTCG dimensions are px or rem only |
| `--sn-drop-shadow-sm` | `0 1px 2px rgb(0 0 0 / 0.15)` | internal | not mapped to a DTCG type by gen-tokens.mjs |
| `--sn-animate-spin` | `spin 1s linear infinite` | internal | a shorthand animation; DTCG has no type for it |
| `--sn-animate-pulse` | `pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite` | internal | a shorthand animation; DTCG has no type for it |
| `--sn-aspect-video` | `16 / 9` | internal | a ratio; DTCG has no type for it |
| `--sn-shadow` | `var(--sunset-elevation-1)` | internal | not mapped to a DTCG type by gen-tokens.mjs |
