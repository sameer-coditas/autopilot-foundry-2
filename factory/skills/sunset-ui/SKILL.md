---
name: sunset-ui
description: Sunset UI (@coditas-ai/sunset-ui), Coditas's sealed React component library. Read before adding or changing any screen, component, layout, dialog, form, table or style in a Coditas app that uses Sunset.
---

# Sunset UI

Sunset is Coditas's sealed React component library, `@coditas-ai/sunset-ui` (docs for 0.18.0). The same
component looks the same in every Coditas app: you compose it, you never restyle it.
The docs site (sunset-ui.therixai.com) is behind the Coditas login; never fetch it.

## Where the docs are
1. **The installed package first:** `node_modules/@coditas-ai/sunset-ui/agents/` (`global.md`, `rules.md`,
   `components/<component>.md`, `templates/<template>.md`, `sunset-full.md`) and `CHANGELOG.md`. It matches the
   version the app uses.
2. **Otherwise this skill's `reference/`** (a copy of the 0.18.0 pack; `reference/` = the package's `agents/`):
   - `rules.md`: every rule in full (styling policy, exceptions, variables, provider, layout, dialog or drawer,
     common mistakes, lint rules). **Read it before writing Sunset code.**
   - `components/index.md`: the 107 components, one line each; `components/<name>.md`: import, props, examples.
   - `templates/auth-split.md` (full-screen sign-in page; pair it with the `potato` skill),
     `templates/assistant-panel.md` (AI assistant docked beside the page).
   - `guides.md`: setup, using Sunset, icons, motion, A2UI, voice, accessibility, upgrades, MCP server.
   - `tokens.md`: the colour, font, radius, space and motion variables. `app-AGENTS.md`: the app-level AGENTS.md
     Sunset ships.

## Does the repo use it?
Look for `@coditas-ai/sunset-ui` in `package.json` and imports from it. If it does, every new screen is built
from Sunset. If it does not, do **not** add it unless the task asks: it installs from a private registry that
needs a personal token.

## Setting it up (only when the task asks)
- `.npmrc` (committed): `@coditas-ai:registry=https://npm.therixai.com/`. The token goes in `~/.npmrc` or a CI
  secret (`NPM_THERIXAI_PASSWORD`), **never in the repo**.
- `npm install @coditas-ai/sunset-ui recharts` (peers: react and react-dom 19.2+, recharts 3.8+).
- Import `@coditas-ai/sunset-ui/styles.css` and `@coditas-ai/sunset-ui/base.css` once at the entry point.
  Default theme only: never import the `lime`, `outfit` or `violet` themes.
- Wrap the app once in `<SunsetProvider theme="light">`. Give it the router's `navigate` for client-side links
  (Next.js App Router: a `"use client"` `providers.tsx`). Details: `guides.md` "Getting Started".
- Turn on the lint rules: `import sunset from "@coditas-ai/sunset-ui/eslint"`, `...sunset.configs.recommended`.

## The rules
- **Sealed:** never pass `className`, `style`, `asChild` or `render` to a Sunset component (types reject them,
  runtime drops them). Only `HoverCardTrigger`, `ContextMenuTrigger` and `InputGroupButton` accept them.
  No styling under other names either (`wrapperStyle`, `classNames`, `className` in toast options).
- **Layout:** use layout props (`Stack`, `Grid`/`GridItem` with 12 columns, `Page`, `Section`, `PageHeader`;
  see the table in `rules.md`) or wrap the component in your own element. Never target Sunset's internals
  (classes, `data-slot`, DOM) from your CSS.
- **Everything inside `SunsetProvider`.** Without it, overlays (dialog, menu, select, popover, tooltip) throw in
  development. A modal of your own renders into `useSunsetPortalContainer(...)`.
- **Variables:** read `--sunset-*` colour, font, radius, space and status tokens with `var()`. Never set or
  override `--sunset-*` or `--sn-*`. No raw hex or `rgb()` colours; status markers use `--sunset-status-*` and
  `--sunset-destructive*`. Spacing only from `--sunset-space-*`.
- **Gaps:** 12px between content blocks, already set by `Grid`, `StatCardRow`, a row `Stack` of cards, `Page`,
  `Section` and `SidebarInset`. Never set your own `gap`. Never set card heights or widths.
- **Dialog or drawer:** a `Dialog` (centred) to confirm, for a one-step create or edit form of any length
  (`size` md/lg), a blocking decision or a one-item preview; `AlertDialog` for yes/no. A drawer (`Sheet`) for
  list-row detail, filters, settings or a side task, **never** a create or edit form. A multi-step form gets its
  own page. No drawer on a drawer, no dialog on a dialog (a dialog on a drawer is fine). Inside a dialog: no
  decorative hints or info alerts; a field description for a format or limit, and one destructive `Alert`
  for an error the action returned, are fine.
- **Controlled pairs:** `checked`/`onCheckedChange`, `value`/`onValueChange`, `open`/`onOpenChange`, or the
  `default…` prop. Never your own `<button>`, `<a>`, `<input>` or `<select>` inside a `…Trigger`.
- **Icons:** Phosphor only (`@phosphor-icons/react`). Picture icons `weight="duotone"`; glyphs (check, minus,
  plus, x, carets, arrows, chevrons, dots, spinner) use the default weight.
- **App-wide design rules:** no icons on primary or secondary buttons; buttons inside a card are size
  `small`; a card headed by text gets an icon chip (`CardTitle` `chip`); badges are filled; the left `Sidebar`
  is always present (expanded or collapsed); fields are 40px high.
- **No other kit:** no other UI component library or icon set, no copied Sunset or shadcn source
  (`components/ui`), never fetch component code from upstream vendors. A gap goes to the Sunset request form
  (`rules.md`, "When something is missing"); say so in your notes rather than hand-rolling the component.
- **Tests:** Sunset renders in jsdom as is; wrap a test in `SunsetProvider` when it opens a dialog, menu or
  select. Jest needs a `transformIgnorePatterns` line (`guides.md`, "Testing your app").
