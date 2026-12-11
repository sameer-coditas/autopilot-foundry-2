<!-- Source: @coditas-ai/sunset-ui 0.18.0 agents/sunset-full.md, lines 1-1230 (the guides; the
     component pages are in components/, tokens in tokens.md). Saved 2026-12-11. -->
---
name: sunset-full.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/sunset-full.md.

# Sunset UI: full documentation

- Sunset components cannot be restyled; never pass className, style, asChild or render.
- Use layout props or your own wrapper elements for layout.
- Everything must be inside SunsetProvider.
- Picture icons use weight="duotone". Glyphs (check, minus, plus, x, carets, arrows, chevrons, dots, spinner) use the default weight. Sunset gives every Phosphor icon the bold line.
- Dialog (centred) to confirm, for a one-step create or edit form of any length (`size` md/lg for a wide one; a tall one scrolls with its title and buttons in view), a blocking decision or a one-item preview; a drawer (side Sheet) for list-row detail, filters and settings, or a side task, never a create or edit form; a multi-step form gets its own page. Inside a dialog: no decorative hints or info alerts, but a field description for a needed format or limit, and one destructive Alert for an error the action returned, are fine. Never a drawer on a drawer or a dialog on a dialog; a dialog on a drawer is fine.
- Gaps between blocks in the content area are 12px. Never set your own gap: Grid, StatCardRow, a row Stack of cards, Page, Section and SidebarInset already use it.
- Cards in a GridItem or a row Stack share the row's height (CardFooter at the bottom) and, in a Stack, its width. A CardContent with a Table or a list of ListRows/Items stops at 480px with Show all. Don't set card heights or widths yourself.
- Never copy Sunset source into an app or fetch component code from upstream vendors — install the package (@coditas-ai/sunset-ui).

# Getting Started

The guide for developers: set up an app to use Sunset (once per app), then build with it inside its
rules. Designers: start with [Using Sunset](/docs/using-sunset).

## 1. Sign in to the registry

`@coditas-ai/sunset-ui` is published to a private npm registry, `https://npm.therixai.com`. Sign in
there with your Coditas account. The **Setup guide** on that page shows your personal token, ready to
copy.

The token lasts 30 days. When it expires, installs fail with a `401`: sign in again and copy the new one.

## 2. `.npmrc`

Tell npm where `@coditas-ai` packages come from. In your project's `.npmrc`, committed:

```ini
@coditas-ai:registry=https://npm.therixai.com/
```

Only `@coditas-ai` packages come from this registry. Everything else still comes from the public npm
registry.

Your token goes in `~/.npmrc`, in your home folder, never in the project:

```ini
//npm.therixai.com/:_authToken=<your token>
```

**In CI**, don't use a personal token: it expires and is tied to you. Ask the registry admin for the
read-only CI account, store its password as the secret `NPM_THERIXAI_PASSWORD`, and log in before
installing:

```sh
BODY=$(node -e 'console.log(JSON.stringify({name: "ci-reader", password: process.env.NPM_THERIXAI_PASSWORD}))')
TOKEN=$(curl -fsS -u "ci-reader:$NPM_THERIXAI_PASSWORD" -X PUT \
  -H 'content-type: application/json' -d "$BODY" \
  https://npm.therixai.com/-/user/org.couchdb.user:ci-reader \
  | node -e 'let d="";process.stdin.on("data",c=>d+=c).on("end",()=>console.log(JSON.parse(d).token))')
npm config set //npm.therixai.com/:_authToken "$TOKEN"
```

Save those lines as `scripts/npm-login.sh` in your repo. Then:

**GitHub Actions**, before `npm ci`:

```yaml
- name: Log in to npm.therixai.com
  run: sh scripts/npm-login.sh
  env:
    NPM_THERIXAI_PASSWORD: ${{ secrets.NPM_THERIXAI_PASSWORD }}
- run: npm ci
```

**Docker**: pass the password as a build secret, so it never lands in an image layer, and log in in the
same `RUN` as the install:

```dockerfile
# syntax=docker/dockerfile:1
FROM node:22-slim AS deps
WORKDIR /app
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates && rm -rf /var/lib/apt/lists/*
COPY package.json package-lock.json .npmrc scripts/npm-login.sh ./
RUN --mount=type=secret,id=npm_therixai_password \
    NPM_THERIXAI_PASSWORD="$(cat /run/secrets/npm_therixai_password)" sh npm-login.sh \
    && npm ci \
    && npm config delete //npm.therixai.com/:_authToken
```

```sh
docker build --secret id=npm_therixai_password,env=NPM_THERIXAI_PASSWORD .
```

In GitHub Actions, `docker/build-push-action` takes the same secret:
`secrets: npm_therixai_password=${{ secrets.NPM_THERIXAI_PASSWORD }}`.

## 3. Install

```sh
npm install @coditas-ai/sunset-ui recharts
```

pnpm: `pnpm add @coditas-ai/sunset-ui recharts`.

`react` and `react-dom` (19.2 or later) and `recharts` (3.8 or later) are peer dependencies. You build charts from
recharts' parts yourself, and they must be the same copy Sunset's chart components use, so it's needed
even if you don't use charts.

**One component at a time.** Each component also has its own entry point, named after its file:
`import { Button } from "@coditas-ai/sunset-ui/button"`, `import { SunsetProvider } from
"@coditas-ai/sunset-ui/sunset-provider"`. They're the same components the main entry point exports.
Use them when your bundler can't drop the components you don't use: in a Next.js App Router page,
importing one component from `@coditas-ai/sunset-ui` ships them all.

## 4. `styles.css`

```ts
import "@coditas-ai/sunset-ui/styles.css"
```

Every Sunset component's own look. Import it once, at your app's entry point (a Next.js root layout, a
Vite `main.tsx`). Your own CSS can't override it, even a plain `button { background: red }`: that's
deliberate.

**Inside `SunsetProvider`, Sunset's look wins over your app's old brand.** Since 0.14.1:

- **Every button is flat.** No `button`, `[role="button"]` or button-type `input` inside the provider
  shows a background image, your own included, so an old brand's gradients disappear. Outside the
  provider your buttons keep them.
- **The provider's area always shows Sunset's background**, whatever colour or gradient your CSS
  gives it. `background={false}` still turns it off.
- **With `canvas`, the whole page does too:** `<html>` and `<body>` get Sunset's background colour and
  lose any background image your CSS sets.

These rules are `!important`, so no class, `!important` or Tailwind `!` utility in your app overrides
them.

### Theme

Every Coditas app uses the `default` theme: the Coditas palette, Coditas blue on warm light grey, ink
text, Inter and Urbanist, 12px corners, and deep navy in dark mode. `styles.css` includes it; there is
nothing else to import. The other theme files in the package (`lime`, `outfit`, `violet`) are internal
to these docs' templates: don't import them in an app.

## 5. `base.css`

```ts
import "@coditas-ai/sunset-ui/base.css"
```

Sunset's fonts, colours and typography for your own plain content inside `SunsetProvider`: body text,
headings, paragraphs, links, quotes. Nothing outside the provider is touched. **Lists are opt-in:**
bullets and numbering apply only inside an element with the `sunset-prose` class, so a navigation list
or a card built from `<ul>` isn't given bullets by accident.

**It never styles form controls** (`button`, `input`, `select`, `textarea`, `label`). Those are what
embedded third-party widgets (a checkout, a chat, a map) are built from, and restyling them by tag would
reach into those widgets. Every Coditas app imports `base.css`.

**Your own CSS wins over it.** `base.css` is in the `base` cascade layer, so your classes, Tailwind 4
utilities included, override it, and it only fills in where your app sets nothing. In a Tailwind 3 app,
Tailwind's preflight wins over it too: plain headings and links look as they do on the rest of your page.

**Keep it off a screen you haven't moved to Sunset yet.** Add `data-sunset-base="off"` to any element,
and nothing in `base.css` applies to it or inside it:

```tsx
<div data-sunset-base="off">
  <LegacyReport />
</div>
```

## 6. `SunsetProvider`

Wrap your app, or the part of it that uses Sunset, once:

```tsx
import { SunsetProvider } from "@coditas-ai/sunset-ui"

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <SunsetProvider theme="light">{children}</SunsetProvider>
      </body>
    </html>
  )
}
```

It does three things:

- **Scopes Sunset's styles and theme** to the element it renders, and gives dialogs, menus and toasts a
  container to open into.
- **Includes a `TooltipProvider`**, so tooltips work anywhere without their own setup.
- **Resolves the theme** for every component inside.

`theme` is `"light"` (the default), `"dark"` or `"system"` (follows the operating system live). If
your app has its own theme switch, pass its resolved value (`"light"` or `"dark"`) rather than running
two theme systems. Providers can be nested: each sets the theme for everything inside it.

**Without a provider, components that open over the page throw on their first render in development**,
naming the component: the page goes blank. In production they fall back to an unstyled, light
container and warn once.

## 7. Client-side navigation

Every Sunset component that renders a link — `Button`, `Item` and `Marker` with `href`, `BreadcrumbLink`,
`PaginationLink`, `SidebarMenuButton` and `SidebarMenuSubButton` with an `<a>` child,
`NavigationMenuLink`, `HoverCardTrigger` — renders a real `<a href>`. By default a click loads the page.
Give `SunsetProvider` your router's `navigate` function and an ordinary left click goes through your
router instead, with no full page load. Ctrl/Cmd-click, Shift-click, the middle button,
`target="_blank"`, `download`, links to other sites and jumps within the page keep the browser's
behaviour.

**Next.js (App Router).** The root layout is a server component, so put the provider in a small client
component:

```tsx
// app/providers.tsx
"use client"
import { useRouter } from "next/navigation"
import { SunsetProvider } from "@coditas-ai/sunset-ui"

export function Providers({ children }: { children: React.ReactNode }) {
  const router = useRouter()
  return (
    <SunsetProvider theme="light" navigate={(href) => router.push(href)}>
      {children}
    </SunsetProvider>
  )
}
```

and use `<Providers>{children}</Providers>` in `app/layout.tsx` in place of `SunsetProvider`.

**React Router.** Inside the router (a component rendered by `RouterProvider` or `BrowserRouter`):

```tsx
import { useNavigate } from "react-router"
import { SunsetProvider } from "@coditas-ai/sunset-ui"

export function Providers({ children }: { children: React.ReactNode }) {
  const navigate = useNavigate()
  return (
    <SunsetProvider theme="light" navigate={(href) => navigate(href)}>
      {children}
    </SunsetProvider>
  )
}
```

`navigate` gets the `href` exactly as you wrote it. If your router needs rendered links to differ —
a base path, for example — pass `resolveHref` too: it turns each `href` into the one rendered in the
page, while `navigate` still gets the original. A nested `SunsetProvider` without its own `navigate`
uses its parent's.

## The styling policy

Sunset components can't be restyled. That's the point of the library: the same component looks the same
in every Coditas app.

- **No `className`, `style`, `asChild` or `render`.** TypeScript rejects them on every component, and
  at runtime they're dropped, whether they come from plain JavaScript, `as any` or a spread object. In
  development each component warns once, naming itself and the props it dropped:
  `[sunset-ui] <Button> doesn't accept className, style; dropped.` Production drops them silently.
- **No styling under other names** either: a chart tooltip's `wrapperStyle`, `classNames` on `Calendar`,
  `className` inside toast options.
- **For layout, wrap the component in your own element**:
  `<div className="mt-4"><Button>Save</Button></div>`. Some components also take [layout
  props](#layout).
- **Don't target Sunset's internals from your CSS.** Its internal classes, `data-slot` attributes and DOM
  structure can change in any release, including a patch.
- **It's a guardrail, not a security boundary.** It stops accidental and casual restyling. Someone
  determined can still reach a component through React's internals; that isn't supported.

Three components accept some of these props for structural reasons: see [Styling policy &
exceptions](/docs/exceptions).

**Status colours are yours to read.** For your own status markers (a dot, a row tint, a chart series),
use Sunset's status tokens rather than your own hex values: `--sunset-status-success`,
`--sunset-status-warning` and `--sunset-status-info`, each with `-foreground` (text on it), `-subtle` (a
tinted background) and `-subtle-foreground` (text on that), and `--sunset-destructive` with
`--sunset-destructive-subtle` for errors. They're stable: a rename or removal is a breaking change.
Read them with `var(...)`; never set them.

## Layout

For page layout, use `Page` (the blocks of a page), `PageHeader` (its title, description and actions), `Section` (vertical space between blocks), `Grid` with
`GridItem` (12 columns) and `Stack` (a row or column with a gap). A few other components take layout
props. For anything else, use the wrapper pattern above.

| Component | Layout props |
|---|---|
| `Stack` | `direction`, `gap`, `align`, `justify`, `wrap` |
| `Grid` | `gap` |
| `GridItem` | `span`, `spanMd`, `spanLg` (1 to 12) |
| `Button` | `fullWidth`, `square` (icon-only), `noHover`, `href` (renders a link) |
| `Input` | `size` (`default`, `sm`) |
| `SelectTrigger`, `ComboboxInput` | `fullWidth` |
| `Avatar` | `shape` (`circle`, `square`), `size` |
| `Card` | `size` (`default`, `sm`) |
| `SheetContent`, `DrawerContent` | `size` (`sm` to `full`) |
| `DropdownMenuContent` | `width` (`auto`, `trigger`, `sm`, `default`, `lg`) |
| `ScrollArea`, `CarouselContent` | `height`, `maxHeight` |
| `ChartContainer` | `height`, `minHeight` |
| `Carousel` | `itemsPerView` (1 to 4) |
| `SidebarProvider` | `width`, `widthIcon`, `widthMobile` |
| `SidebarMenuButton` | `variant="highlighted"` for one prominent action |

## Common mistakes

- **No `SunsetProvider`.** Components that open over the page (dialogs, menus, popovers, selects)
  need it. Without it they throw in development, so the page goes blank rather than the dialog failing
  later: most on their first render, `Select`, `Tooltip` and `DropdownMenu` when they open. In production
  they fall back to working unstyled and warn once.
- **Sunset inside your own modal.** A modal of your app's own (not Sunset's `Dialog`) that renders into
  `<body>` puts the Sunset parts inside it outside the provider's element, where Sunset's colours and
  sizes live, so they lose their look. Render it into Sunset's container instead: most modal libraries
  take a `container` prop, and `useSunsetPortalContainer("MyModal")` returns it.
- **Setting a value without its handler.** `checked` without `onCheckedChange`, `value` without
  `onValueChange`, `open` without `onOpenChange`: the control freezes, and clicking it does nothing. Pass
  both, or use the `default…` prop (`defaultChecked`, `defaultValue`, `defaultOpen`) to let the component
  manage itself.
- **Putting a control inside a trigger.** A trigger (`DialogTrigger`, `PopoverTrigger`, `TooltipTrigger`,
  …) merges onto a single Sunset control: a `Button`, a `Toggle`, an input, another trigger, a menu item.
  Anything else (text, an icon, an `Avatar` or `Badge`) is content, and the trigger renders its own button
  around it. What doesn't work is a control that isn't one of those inside a trigger, such as your own
  button or a `ToggleGroup`: it ends up nested inside the trigger's button, and Sunset logs an error in
  development. For a tooltip, `merge` on `TooltipTrigger` puts it on your own element directly.

## Testing your app

Sunset renders in jsdom (Vitest or Jest) with no `SunsetProvider` and no shims: closed overlays, `Tabs`
and `Tooltip` work as they are. Wrap the test in `SunsetProvider` when it opens a dialog, menu or select.

Sunset ships ES modules. **Vitest** needs nothing. **Jest** compiles them with your Babel setup if you let
it, with one line in `jest.config`:

```js
transformIgnorePatterns: ["/node_modules/(?!(@coditas-ai/sunset-ui|@shadcn/react)/)"],
```

`@shadcn/react` is the one package Sunset depends on that is also ES modules only.

## Lint rules

The package ships ESLint rules for these rules, so a mistake shows in the editor rather than in review.
With ESLint 9 and `typescript-eslint`'s parser for `.tsx`:

```js
// eslint.config.mjs
import sunset from "@coditas-ai/sunset-ui/eslint"
import tseslint from "typescript-eslint"

export default [
  { files: ["**/*.{jsx,tsx}"], languageOptions: { parser: tseslint.parser }, ...sunset.configs.recommended },
]
```

| Rule | Catches |
|---|---|
| `sunset/no-seal-bypass` | `className`, `style`, `asChild` or `render` on a Sunset component, also in a spread object or toast options |
| `sunset/no-raw-color` | A hex, `rgb()` or other colour value in JSX: read a Sunset token instead |
| `sunset/no-arbitrary-values` | A Tailwind arbitrary value (`w-[13px]`) in your own `className` |
| `sunset/no-token-override` | Setting a `--sunset-*` or `--sn-*` variable |
| `sunset/no-foreign-ui-imports` | Another component kit, other icon sets, or copied component source (`components/ui`); `{ allow: [...] }` lets one through |
| `sunset/require-provider` | An app root (`app/layout`, or the file that calls `createRoot`) without `SunsetProvider` |
| `sunset/controlled-pair` | `checked`, `value`, `open` or `pressed` without its handler |
| `sunset/trigger-child` | Your own `<button>`, `<a>`, `<input>` or `<select>` inside a trigger |
| `sunset/overlay-stacking` | A dialog in a dialog, or a drawer in a drawer |
| `sunset/icon-weight` (warning) | A picture icon without `weight="duotone"`, or a glyph with a weight |
| `sunset/no-own-gap` (warning) | Your own element setting `gap` |
| `sunset/card-size` (warning) | A wrapper setting a `Card`'s height or width |

## shadcn registry

The package ships a shadcn registry. An item adds a component's or template's example to your app: a page
that imports it from the package, never its source. From the app's folder, with a `components.json`:

```sh
npx shadcn add ./node_modules/@coditas-ai/sunset-ui/registry/dialog.json
```

`registry.json` there lists every item; `sunset-ui.json` adds the package itself.

## Reading the docs without a login

This site sits behind the Coditas login. The same content ships in the package, readable offline and by
coding agents: `node_modules/@coditas-ai/sunset-ui/agents/sunset-full.md` (these guides and every
component's API and examples in one file), one file per component in `agents/components/`, and
`llms-full.txt`. `CHANGELOG.md` there has every release's changes.

## Staying up to date

Sunset is at version 0.x. While it's below 1.0, a **minor** release (0.2 → 0.3) can include breaking
changes; a **patch** release (0.2.0 → 0.2.1) never does. [System Updates](/docs/system-updates#how-updates-reach-your-app)
has a Renovate config that opens a pull request for every release and merges patch releases on its own.
Read the changelog before merging a minor one.

## Asking for something, or reporting a bug

Fill in the **[Sunset request form](https://forms.gle/CDDGwNeMXHQZkq1UA)** and choose the type: **bug**, **new
variant** (a new option on an existing component), **new component**, or **question**. For a bug,
include the component, the package version, what you tried, what you expected and what happened.

Please don't work around a gap by copying Sunset's source into your app: fixes then stop reaching you.


# Using Sunset

Sunset is Coditas's library of user-interface components: buttons, forms, menus, dialogs, charts and the
parts of an AI chat. Every Coditas app builds its screens from the same pieces, so every app looks and
behaves the same way.

This guide is for designers. Developers: [Getting Started](/docs/getting-started) covers installing
Sunset and building with it. Requests and bug reports from both go through one form (see [Asking for
something new](#asking-for-something-new)).

## What Sunset is

Sunset is a set of ready-made building blocks for app screens. A button is a block. So is a text box,
a menu, a pop-up window, a table and a chart. Developers call these blocks **components**.

Every Coditas app is built from the same blocks.

## The one rule

**A Sunset block looks the same in every Coditas app. No app can change how it looks.**

For example, the Save button in one Coditas app is exactly the same as the Save button in any other
Coditas app. Same colour, same shape, same space inside.

This is on purpose. Apps stay consistent with each other. And when a block is improved in Sunset,
every app gets the improvement.

What this means for your designs:

- **Use the blocks as they are.** If a screen needs a button, pick one of Sunset's buttons. Don't draw a
  new one.
- **If a block doesn't fit, ask for a change to Sunset.** Don't design a one-off version for one app.
  Once Sunset has it, every app can use it.
- **The page layout is yours.** Where each block goes, how wide a column is, and how much space sits
  between blocks are up to the design of the page.

## What's available

The blocks are grouped by what they're for. Each one has its own page, with live examples you can try.

- [Foundations](/docs/foundations/sunset-provider): the setup every app needs.
- [Actions](/docs/components/actions/button): buttons, and on/off buttons.
- [Forms](/docs/components/forms/input): text boxes, checkboxes, switches, drop-down lists, date pickers, a step-by-step questionnaire.
- [Overlays](/docs/components/overlays/dialog): things that open over the page: pop-up windows, side panels, menus, tooltips, a search box for commands.
- [Navigation](/docs/components/navigation/sidebar): side menus, tabs, breadcrumbs ("Home › Settings"), page numbers.
- [Layout](/docs/components/layout/card): cards, sections that open and close, scrolling areas, rows in a list.
- [Data display](/docs/components/data-display/table): tables, charts, profile pictures, labels, slideshows.
- [Feedback](/docs/components/feedback/alert): messages, pop-up notifications, progress bars, loading placeholders.
- [AI Components](/docs/components/ai/composer): the parts of an AI chat: the message box, messages, chat bubbles, attached files, and animated "thinking" dots.

## What you can choose

Each block comes with a few set options. You choose from them.

**A look.** A block can have a few preset looks. Developers call them **variants**. For example, the same
button can be filled, outlined or plain text:

<!-- preview: guide/guide-button-looks -->

**A size.** Many blocks come in a few sizes. For example, a button can be small, medium or large:

<!-- preview: guide/guide-button-sizes -->

**Some layout.** A few blocks can stretch or change width in set ways. For example, a button can fill
the whole width of its column, and a side panel can be narrow or wide:

<!-- preview: guide/guide-full-width -->

**Light or dark.** Every block has a light version and a dark version. The app picks one, and every
block follows:

<!-- preview: guide/guide-light-dark -->

## What you can't change

Some things are the same in every app, and can't be changed for one app. Here is what you might want
to ask for, and what to do instead.

- **Colours.** *"Can I make this button green for my app?"* No. Every Coditas app uses the same button
  colours. If the colour doesn't work for a real reason (say, green is needed to mean "approved"),
  request a new look for the button.
- **Fonts and text size.** *"Can the text in this menu be bigger?"* No. Every app uses the same fonts
  and text sizes inside the blocks. If the text is hard to read, report it as a bug: it's then fixed
  for every app.
- **Corner roundness.** *"Can this card have square corners?"* No. Corners are the same everywhere.
  If a design really needs a different shape, request a new look.
- **Space inside a block.** *"Can this button have more space around its text, so it's bigger?"* Not
  directly, but you can choose a bigger size. If none of the sizes works, request a new size.

The space *between* blocks is different: that's the page layout, and it's up to you.

## Asking for something new

If Sunset doesn't have what your design needs, or something looks wrong, fill in the
**[Sunset request form](https://forms.gle/CDDGwNeMXHQZkq1UA)** and choose the type of request:

- **Bug:** something doesn't work, or doesn't look right.
- **New variant:** a new look or size for a block Sunset already has. For example, a green button.
- **New component:** a block Sunset doesn't have at all. For example, a star rating.
- **Question:** anything else.

Say what your design needs, and where it's used. Add a screenshot or a sketch.

## Prototyping with AI tools

An AI tool can build a clickable prototype from Sunset's real blocks. Then what you try out is what
developers will build.

Give the tool Sunset's instructions for AI tools. They come with Sunset itself: in any project that
has Sunset installed, they're in the file `node_modules/@coditas-ai/sunset-ui/llms.txt`, with the full
reference, `llms-full.txt`, next to it. Together they list every block, and tell the tool Sunset's
rules. (This site is private to Coditas, so AI tools can't read it; point them at those files instead.)

The [Prompt Library](/docs/agents/prompts) has a complete prompt you can paste into the tool: change
the screen description at its end to the screen you want.

If the tool can't install the package (it's private to Coditas), ask a developer to set up a project
the tool can work in.

## Finding a component

- Press **Search** at the top of any page (or `⌘K`) and type what you need: "date", "menu", "table".
- Or browse the sidebar: **Components** is grouped by what a block is for. **Blocks** and **Templates**
  are larger ready-made compositions.
- Each page has live examples, the options a block accepts, and **Copy page**, which copies the page as
  Markdown for an AI tool. The [Prompt Library](/docs/agents/prompts) has a complete prompt: copy it,
  then change the screen description at its end.

## Installing from the registry (developers)

Sunset is published to the private registry `https://npm.therixai.com`. Add this line to the project's
`.npmrc` and commit it:

```ini
@coditas-ai:registry=https://npm.therixai.com/
```

Then sign in (your token goes in `~/.npmrc`, not the project) and run
`npm install @coditas-ai/sunset-ui recharts`. The full setup, including CI, is in
[Getting Started](/docs/getting-started).

## Lab, Ready, Published

A request moves through three stages: **Lab** (being tried, can change or be dropped), **Ready**
(finished and merged, waiting for a release) and **Published** (released to the registry). What is
waiting for a release, and the full workflow, are on [Roadmap & Requests](/docs/roadmap). Released
changes are in [System Updates](/docs/system-updates).


# Iconography

Sunset's icons are Phosphor's (`@phosphor-icons/react`), plus twelve AI icons of Sunset's own drawn on the same grid. No other icon set.

## The line

Inside `SunsetProvider`, every Phosphor icon gets Phosphor's bold line: its outline is stroked so the 16-unit line becomes 24 (on its 256 grid). You don't pass `weight="bold"`; you get it. Sunset's AI icons are drawn with the same 24-unit line, round caps and joins.

## Weight

- **Picture icons use `weight="duotone"`:** anything that pictures a thing (a chart, a user, a folder, a bell). The 20% fill is what makes them Sunset's.
- **Glyphs use the default weight:** check, minus, plus, x, the carets, arrows and chevrons, the dots, the spinner. They're marks, not pictures, and a fill would blur them.
- Never `thin`, `light` or `fill`.

The lint rule `sunset/icon-weight` checks this.

## Size

Inside a Sunset component, the component sizes the icon: don't pass `size`.

| Where | Size |
|---|---|
| A `Button`, menu item, input, alert or sidebar item | 16px (`xs` and `sm` buttons: 14px; `lg` and `xl`: 20px) |
| Inline with body text, on its own | 16px (`size={16}`) |
| A list row's leading icon, a card's header | 20px |
| An empty state or a first run | not an icon: use an [illustration](#illustrations) |

## Colour

An icon takes the colour of the text around it (`currentColor`). Colour one only to carry meaning, with a status token: `var(--sunset-status-success)` and its siblings. Never a hex value.

## Icons by context

| Context | Use |
|---|---|
| Sidebar and navigation | A picture icon per item, duotone |
| A button with text | A glyph for the action (plus, x, arrow), or a picture for the object (download, share), before the text |
| An icon-only button | `square`, and an `aria-label` that says what it does |
| Status | The status component's own icon (`Alert`, `Badge`, `Banner`): don't add one |
| AI moments | Sunset's AI icons (below) |

## AI icons

Twelve icons for what an assistant does, which Phosphor doesn't have. They're Sunset components: import them from `@coditas-ai/sunset-ui`. Duotone by default, `weight="regular"` for the line alone; `size` like Phosphor's (default `1em`); `label` makes one an image with that name, otherwise it's decorative.

| Icon | For |
|---|---|
| `AiThinkingIcon` | The assistant is reasoning |
| `AiToolUseIcon` | It is calling a tool |
| `AiCitationIcon` | A quoted passage in an answer |
| `AiSourceIcon` | A document an answer came from |
| `AiAgentIcon` | An agent, or the assistant itself |
| `AiHandoffIcon` | Passing a task to a person or another agent |
| `AiVoiceIcon` | Voice input or output |
| `AiInterruptIcon` | Stop the answer |
| `AiRegenerateIcon` | Answer again |
| `AiBranchIcon` | Fork the conversation |
| `AiMemoryIcon` | What the assistant remembers |
| `AiContextIcon` | What the model can see |

## Illustrations

Six spot illustrations for empty and end states, drawn only in Sunset's colour tokens so they follow every theme and mode: `<Illustration name="no-data" />`, with `no-results`, `error`, `offline`, `first-run` and `done`. Put one in an `Empty`'s media slot, above its title. One per screen, never decorative filler.


# Motion

How Sunset moves, and how your own screens should move beside it. Three durations and two easings, which are tokens you can read, cover nearly all of it. Sunset's components use them; a few hand-tuned AI animations (the suggestions' deal-in, ThinkingOrb, BorderBeam) keep timings of their own. This page is for the motion you add yourself.

## The tokens

| Token | Value | For |
|---|---|---|
| `--sunset-duration-fast` | 120ms | Colour and small changes: hover, press, focus |
| `--sunset-duration-base` | 200ms | A control changing state, a menu or popover opening |
| `--sunset-duration-slow` | 320ms | Something large moving: a drawer, the sidebar, a panel |
| `--sunset-ease-standard` | `cubic-bezier(0.25, 0.1, 0.25, 1)` | Most transitions |
| `--sunset-ease-emphasised` | `cubic-bezier(0.2, 0.8, 0.2, 1)` | Things arriving: they start fast and settle |

Read them with `var()`; never set them. In your own motion, use no other durations or curves, except for an ambient loop.

## What moves, and how

| Moment | Duration | Easing | What changes | In Sunset |
|---|---|---|---|---|
| Hover, press, focus | fast | standard | colour, background, shadow only | Buttons, menu items, rows |
| State change | base | standard | position or size of one part | Switch thumb, tab indicator, accordion, checkbox |
| Enter | fast to base | emphasised | opacity from 0, scale from 95% | Dialogs, popovers, menus, tooltips, selects |
| Exit | fast | standard | the reverse of its enter, quicker | The same |
| Large move | slow | standard | a panel's position or width | Sheet, Drawer, the sidebar, AssistantPanel |
| Ambient AI | a long loop (over 1s) | linear or ease-in-out | shimmer, orbit, a travelling light | ThinkingLine, ThinkingOrb, BorderBeam, Shimmer |

- **Exits are shorter than enters.** The user has finished with it; don't make them wait.
- **Move little.** A menu scales from 95%, not from 0; a toast slides its own height, not across the page.
- **Animate opacity and transform.** Width, height and position animate only for the large moves listed above.
- **Ambient motion only while something is happening.** A shimmer or an orb runs while the assistant works and stops the moment it's done. Never loop motion on a page at rest.

## Choreography

- **Stagger** a short list as it arrives: each item 50–70ms after the one before, five items at most; the rest arrive with the fifth. Suggestions deal their pills in 70ms apart.
- **Sequence** a container before its content: the panel opens, then what's in it fades in. Never the other way round.
- **One thing at a time.** Two things entering at once in different places split the eye: delay the lesser one.
- **Nothing moves on first load** except a loading state. A page arrives as it is.

## Reduced motion

When the operating system asks for less motion (`prefers-reduced-motion: reduce`), Sunset's own motion becomes instant:

- Dialogs, menus and drawers appear and disappear at once, with no fade, scale or slide.
- Loops (shimmer, orb, border beam) stop on their still state.
- Colour changes switch at once.

This covers Sunset's components only. Your own motion inside the provider is yours: wrap it in `@media (prefers-reduced-motion: no-preference)`, or turn it off under `reduce`.


# A2UI surface

`SunsetSurface` draws a screen an agent describes in A2UI JSON, from a fixed catalog of Sunset parts. It is experimental and client-only, and it follows A2UI spec v0.9.

The agent sends messages. Sunset draws only the parts in the catalog below, so what shows up is always a sealed Sunset component. Anything else shows a fallback text instead.

<!-- preview: guide/guide-a2ui-surface -->

The demo plays a fixed stream of v0.9 messages in steps. Press Play to watch the card build up, then press the button to see the action reach the page.

## Install and use

`SunsetSurface` lives in its own entry, `@coditas-ai/sunset-ui/a2ui`. Apps that don't import it never load it. It needs the DOM, so in Next.js load it on the client only.

```tsx
"use client"
import dynamic from "next/dynamic"

const SunsetSurface = dynamic(() => import("@coditas-ai/sunset-ui/a2ui").then((m) => m.SunsetSurface), { ssr: false })

export function AgentView({ messages }) {
  return <SunsetSurface messages={messages} onAction={(action) => send(action)} fallback="Sorry, that can't be shown." />
}
```

With Vite or any client-rendered app, import it directly: `import { SunsetSurface } from "@coditas-ai/sunset-ui/a2ui"`.

| Prop | What it does |
|---|---|
| `messages` | The agent's v0.9 messages, in order. Append to the array as more arrive; the surface updates in place. |
| `onAction` | Called with the action of a clicked `Button`, an edited field (`Input`, `Textarea`, `Checkbox`, `Switch`, `Select`, `RadioGroup`) or a picked suggestion: `name`, `surfaceId`, `sourceComponentId`, `timestamp` and `context`. |
| `fallback` | The text shown when a message is bad or names something outside the catalog. |

## Send a surface

A surface is three kinds of message: `createSurface` (with this catalog's id), `updateComponents` (the parts, one of them with the id `root`) and, if the parts read data, `updateDataModel`.

```json
[
  { "version": "v0.9", "createSurface": { "surfaceId": "main", "catalogId": "https://sunset-ui.therixai.com/a2ui/catalog.json" } },
  {
    "version": "v0.9",
    "updateComponents": {
      "surfaceId": "main",
      "components": [
        { "id": "root", "component": "Card", "children": ["title", "go"] },
        { "id": "title", "component": "CardTitle", "text": "Ready to approve?" },
        { "id": "go", "component": "Button", "text": "Approve", "action": { "event": { "name": "approve", "context": { "id": 42 } } } }
      ]
    }
  }
]
```

## The catalog

Only these parts render: layout, forms, feedback, two overlays (`Dialog` and `Sheet`, each opened by its own Sunset button) and AI parts. A field's value, a checkbox's `checked` and a suggestion's pick bind to the data model with `{ "path": "/pointer" }`, and the action's `context` can read them back. A part's props are the ones Sunset's own component has: `className`, `style`, `asChild` and `render` are never accepted, and an unknown prop or value shows the fallback. The same catalog ships as JSON Schema in the package, at `@coditas-ai/sunset-ui/a2ui/catalog.json`, for the agent's prompt.

| Part | What it is | Props |
|---|---|---|
| `Card` | A card. Put CardHeader and CardContent inside. | `children`, `as` (`div`, `form`, `section`), `attention`, `floating` (`bottom-right`), `size` (`default`, `sm`), `surface` (`deep`, `default`), `tone` (`destructive`, `info`, `success`, `warning`), `variant` (`default`, `outline`) |
| `CardHeader` | The top of a card; holds a CardTitle. | `children` |
| `CardTitle` | The card's title. | `text`, `level` (`1`, `2`, `3`, `4`, `5`, `6`) |
| `CardContent` | The body of a card. | `children`, `collapse` |
| `Table` | A table of data. Send columns and rows as data, never as row or cell components. | `columns`, `rows`, `bleed`, `caption` |
| `Button` | A button. `action` is sent to the host when it is clicked. | `text`, `fullWidth`, `loading`, `pressed`, `size` (`comfortable`, `compact`, `large`, `medium`, `small`, `xsmall`), `unavailable`, `variant` (`default`, `destructive`, `ghost`, `link`, `link-destructive`, `link-muted`, `outline-destructive`, `primary-outline`, `secondary`), `wrap`, `disabled`, `action` |
| `Badge` | A small status label. | `text`, `dot`, `size` (`count`, `default`, `large`), `variant` (`default`, `destructive`, `ghost`, `gold`, `info`, `link`, `orange`, `outline`, `pink`, `secondary`, `success`, `teal`, `violet`, `warning`) |
| `Stack` | Lays its children out in a row or a column. | `children`, `align` (`center`, `end`, `start`, `stretch`), `direction` (`column`, `row`), `gap` (`0`, `1`, `2`, `3`, `4`, `6`, `8`, `12`), `justify` (`between`, `center`, `end`, `start`), `wrap` |
| `Input` | A text field. `value` binds to the data model; `onChange` is sent to the host on every edit. | `value`, `align` (`center`, `start`), `mono`, `success`, `variant` (`default`, `quiet`), `placeholder`, `disabled`, `onChange` |
| `Grid` | A 12-column grid. Put GridItems inside. | `children`, `columns` (`1`, `2`, `3`, `4`, `5`, `6`, `12`) |
| `GridItem` | A cell of a Grid: `span` columns of 12 (`spanMd`, `spanLg` from those widths up). | `children`, `span` (`1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`), `spanLg` (`1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`), `spanMd` (`1`, `2`, `3`, `4`, `5`, `6`, `7`, `8`, `9`, `10`, `11`, `12`) |
| `Section` | A block of a page with an optional heading. | `children`, `width` (`full`, `narrow`, `prose`, `wide`), `title` |
| `Text` | A line or paragraph of text. | `text`, `size` (`md`, `sm`, `xs`), `tone` (`default`, `muted`) |
| `Separator` | A line between blocks. |  |
| `Textarea` | A multi-line text field. `value` binds to the data model; `onChange` is sent on every edit. | `value`, `placeholder`, `disabled`, `onChange` |
| `Checkbox` | A checkbox with its label. `checked` binds to the data model; `onChange` is sent on every change. | `checked`, `label`, `disabled`, `onChange` |
| `Switch` | An on/off switch with its label. `checked` binds to the data model; `onChange` is sent on every change. | `checked`, `size` (`default`, `sm`), `label`, `disabled`, `onChange` |
| `Select` | A dropdown of options. `value` binds to the data model; `onChange` is sent when the choice changes. | `value`, `options`, `label`, `placeholder`, `onChange` |
| `RadioGroup` | One choice from a short list, all visible. `value` binds to the data model; `onChange` is sent when it changes. | `value`, `options`, `label`, `onChange` |
| `Alert` | A message about the page or a task. | `shape` (`card`, `default`), `variant` (`default`, `destructive`, `info`, `success`, `warning`), `title`, `description` |
| `Progress` | How far a task has got. | `tone` (`destructive`, `info`, `neutral`, `success`, `warning`), `variant` (`circular`, `default`, `ticked`), `value`, `label` |
| `Dialog` | A button that opens a dialog over the page; `children` are drawn inside it. | `children`, `trigger`, `title`, `description` |
| `Sheet` | A button that opens a drawer from the side; `children` are drawn inside it. | `children`, `trigger`, `title`, `description`, `side` (`left`, `right`) |
| `Message` | One chat message: the assistant's at the start, the user's (`align: end`) at the end. | `children`, `align` (`end`, `start`) |
| `Suggestions` | Suggested questions as pills. A pick writes the question to `value` (bind it to the data model) and sends `onPick`. | `value`, `items`, `onPick` |
| `ThinkingOrb` | The animated orb that shows the assistant is working. | `size` (`20`, `64`, `128`), `state` (`working`, `searching`, `solving`, `listening`, `connecting`, `weaving`, `composing`, `breathing`, `shaping`) |

## Rules

- **Only catalog parts render.** A component outside the catalog is not drawn: the fallback shows, with one warning in development.
- **Table takes data, not row nodes.** Send `columns` and `rows`. Never send rows or cells as components.
- **A bad message never crashes the app.** The surface shows the fallback.
- **Spec v0.9, experimental.** The spec version is pinned, and the catalog, props and action shape are expected to change. Pin an exact package version if you depend on it.


# Dialog or drawer

Which overlay to open. A Dialog sits in the middle of the page; a drawer is a Sheet that slides in from the side. Both stay in Sunset: pick by what the user is doing.

## Use a Dialog

- To confirm, delete or discard. For a yes/no question that must not close on an outside click, use AlertDialog.
- For a create or edit form in one step, of any length. Two columns or many fields: `size="md"` or
  `"lg"`. A tall form scrolls inside the dialog, with its title and buttons always in view. A form in
  several steps gets its own page.
- For a decision that must block the page until the user makes it.
- To preview one item that has no list around it.

## Use a drawer (Sheet)

- For the detail of a list row, while the list stays in view beside it.
- For filters and settings panels.
- For a side task the user does while still reading the page.

## What goes inside a dialog

- No decorative hint text and no informational alerts: the title and the fields say it.
- A field's own description is fine when the user must know a format or limit before acting: accepted
  file types, a maximum size, a date format.
- One destructive `Alert` is fine for an error the dialog's action returned: a failed save, or a rejected
  upload with what was wrong (the missing columns, the bad rows). Keep the dialog open so the user can
  fix it (AlertDialogAction's `closeOnClick={false}`, or don't close on a failed submit).

## On phones

Both open as a bottom drawer (Drawer), which the user can drag closed.

## Stacking

- Never a drawer on a drawer.
- Never a dialog on a dialog.
- A dialog on a drawer is allowed: for example, "Discard changes?" when the user closes a drawer with unsaved edits (Dialog's `confirmDiscard` does this for a Dialog).


# Styling policy & exceptions

Every Sunset component rejects `className`, `style`, `asChild` and `render` (see the [styling
policy](/docs/getting-started#the-styling-policy)). **Three components accept some of them**, because
they have to. Everything else is sealed.

| Component | Accepts | Why |
|---|---|---|
| [`HoverCardTrigger`](/docs/components/overlays/hover-card) | `asChild`, `className`, `style` | A *passive* trigger: it wraps existing content (a link, a name) that shows a card on hover. It doesn't create a new control, so there's no nested-button risk, and it has no styling of its own to protect. |
| [`ContextMenuTrigger`](/docs/components/overlays/context-menu) | `asChild`, `className`, `style` | Also passive: the area that opens the menu on right-click is your own content. Its only style is turning off text selection. |
| [`InputGroupButton`](/docs/components/forms/input-group) | `asChild`, `className`, `style` | Sunset's own compositions (Combobox's trigger) need `asChild` on it. It merges a `className` with its own classes rather than replacing them. |

## Sealed since 0.2.0

`Accordion`, `ToggleGroup`, `Calendar` and `InputOTP` used to be on this list, on the belief that their
prop types (discriminated unions) couldn't be sealed. They can: since 0.2.0 they're sealed like every
other component, and each variant still type-checks as before. `Calendar` also rejects react-day-picker's
`classNames`, `styles` and `modifiers*`, and `InputOTP` its `containerClassName` and `render`.

## What "sealed" means

- **In TypeScript**, the props aren't in the component's type, so passing one is a compile error.
- **At runtime**, the component drops them before they reach the DOM, and warns once in development.
- **It's a guardrail, not a security boundary.** It prevents accidental restyling. It can't stop code
  that reaches into React's internals, and that isn't supported.

## Sunset's variables

The [Tokens](/docs/foundations/tokens) page lists them. The rules:

- Inside `SunsetProvider`, your own CSS may read Sunset's colour, font and radius variables (`--sunset-*`) with `var()`.
- Never set or override any `--sunset-*` or `--sn-*` variable.
- The `--sn-*` variables are internal: `styles.css` emits one only when a component uses it, and they may change without notice.
- The layout variables (`--sunset-space-*`, `--sunset-grid-gap`, `--sunset-sidebar-width-icon`, `--sunset-topbar-height`, `--sunset-card-padding*`, `--sunset-item-padding-x*`, `--sunset-card-blur`, `--sunset-ring-width`), the motion variables (`--sunset-duration-*`, `--sunset-ease-*`), the type scale (`--sunset-text-*`), elevation (`--sunset-elevation-*`), the stacking layers (`--sunset-z-*`) and `--sunset-card-fill-opacity` are public, with the colours, fonts and radius.

## App-wide design rules

These apply to every screen built with Sunset (they come from the ORIO design review).

- **Dialogs:** no decorative hint text and no informational alerts inside a dialog. Two things are
  allowed, because the user can't act without them: a field's own description when its format or limits
  must be known first (accepted file types, a size limit), and one destructive `Alert` for an error the
  dialog's action returned (a failed save, a rejected file and why). See [Dialog or drawer](/docs/dialog-or-drawer).
- **Buttons:** no icons on primary or secondary buttons.
- **Cards:** buttons inside a card are size `small`. A card headed by text gets an icon chip: use `CardTitle`'s `chip` prop.
- **Badges:** filled only. `Badge`'s `outline` look was removed.
- **Spacing:** only from the `--sunset-space-*` variables. No other values.

Decisions on record:

- Every field is 40px high: Input, Select, NativeSelect, Combobox, DatePicker, DateRangePicker, YearPicker and InputGroup, the same as Button `medium` (30 Nov 2026; until 0.14, 32px with a 28px `sm`).
- The left primary navigation (`Sidebar`) is always present, with an expanded and a collapsed state.
- `Sheet` and `Drawer` stay available, but not for create or edit forms: a form of any length goes in a `Dialog` (wider and scrolling as it needs: `size`), and a multi-step one gets its own page. Filters and settings panels can be a `Sheet`.


# Voice patterns

How a voice turn works in Sunset: who speaks when, how the user cuts in, what happens when something goes wrong, and how to confirm an action that can't be undone. `VoiceComposer` draws the turn; your app owns the microphone, the speech recognition, the model and the speech output, and tells VoiceComposer which `state` it is in.

<!-- preview: ai/voice-composer-default -->

## The four states

| State | What the user sees | The mic button | Escape |
|---|---|---|---|
| `idle` | The orb breathing, the hint ("Press the microphone and speak.") | Start speaking (`onStart`) | Nothing |
| `listening` | The orb listening, a ring pulsing around the button, the words as they're heard | Stop listening (`onStop`) | Stop listening |
| `processing` | The orb working | Cancel (`onInterrupt`) | Cancel |
| `speaking` | The orb composing, the wave, the words being spoken | Interrupt (`onInterrupt`) | Interrupt |

Screen readers hear the state once each time it changes ("Listening", "Thinking", "Speaking"), and the transcript as it arrives, politely. The mic button keeps focus through every state; only its name and icon change.

## Turn-taking

- One side speaks at a time. Set `listening` only while the microphone is open, and `speaking` only while audio is playing.
- End the user's turn on silence (about 700ms to 1s after the last word) or on the Stop button, whichever comes first. Don't wait for a second silence.
- Go to `processing` the moment the user's turn ends, even if the answer is quick: the orb tells them they were heard.
- After the answer, go back to `idle`. Reopen the microphone by itself only in a hands-free mode the user turned on.

## Barge-in (interrupting)

- The user can always interrupt: the mic button, Escape, or (if your recognition supports it) starting to talk while the assistant speaks.
- On `onInterrupt`, stop the audio at once (no fade longer than 100ms), drop the rest of the answer, and go to `listening` if the user is talking, `idle` if not.
- Keep what was already said in the conversation; mark the answer as cut short rather than deleting it.

## Error recovery

- Didn't catch it (no words, or low confidence): stay in the turn and say so briefly ("Sorry, I didn't catch that."), then go to `idle`. Never guess at a risky request.
- Microphone blocked or missing: open the text fallback (`onSubmit`, "Type instead") and say why in the transcript area.
- Network or model error: go to `idle`, show the error in words in the transcript, and keep what the user said so they don't have to repeat it.
- Every voice flow has the text fallback: some users can't speak, some places are loud, some are quiet.

## Confirming a risky action

- Before anything that spends money, sends a message for the user, deletes, or can't be undone: read back what will happen with the specifics ("Book a table for two at 8pm at Lumen, and charge the card ending 4412?") and wait for a yes.
- Accept a clear yes only ("yes", "confirm", "do it"). Treat anything else, silence included, as no.
- Show the same confirmation on screen with buttons (an AlertDialog), so a user can confirm by touch or keyboard too.
- Say what happened after: "Booked. You'll get an email."

## Mobile

- **Bottom-sheet composer.** On a phone, put the Composer or VoiceComposer in a `Drawer` from the bottom, so it sits under the thumb and over the conversation.
- **Safe area.** VoiceComposer and a bottom Drawer pad themselves by `env(safe-area-inset-bottom)`, so nothing sits under the home indicator. Your page must allow it: `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`.
- **Touch targets.** The voice and chat composers' buttons are at least 44px on a touch screen (`npm run check` in the package enforces it): the mic button is 56px, "Type instead" 48px, the composer's buttons grow from 32px to 44px.

<!-- preview: ai/voice-composer-sheet -->

## Motion

The listening pulse and the speaking wave use their own durations, `--sunset-duration-voice-pulse` (1600ms) and `--sunset-duration-voice-wave` (900ms): slow ambient loops, not transitions. Under reduced motion the ring stands still, half-grown, and the bars hold a fixed shape; the state still shows, and it's still said in words.


# Accessibility

## The standard

Sunset meets **WCAG 2.2 level AA** in every respect, with two exceptions in its default look. Both are
about contrast, and both are met when you pass `contrast="aa"` to `SunsetProvider`:

| | Default look | `contrast="aa"` |
|---|---|---|
| Outlines of fields (Input, Select, Textarea, InputGroup, Combobox, DatePicker), icon-only secondary Buttons and ButtonGroups (WCAG 1.4.11, 3:1) | Below 3:1: the field is told apart by its label, fill and focus ring | 3:1 or more on the page, cards and popovers |
| Text on the brand blue (a primary Button, a selected day) and blue text (links, outline and link Buttons, breadcrumbs, selected states) (WCAG 1.4.3, 4.5:1) | 3.0:1 (white on #4A93FF) and 2.7–3.0:1 (blue on light surfaces) | 6.3:1: dark text on the blue, and a darker blue for text |

The brand blue itself (#4A93FF) never changes: `contrast="aa"` changes only the text and the outlines
around it.

### When to choose `contrast="aa"`

Choose it for public, regulated or accessibility-audited products, and whenever a customer or a
procurement checklist asks for WCAG 2.2 AA. Set it once, on the root `SunsetProvider`; overlays follow it,
and a nested provider inherits it unless it sets its own. The default look suits internal tools where the
lighter outlines and the white-on-blue buttons are the house style.

## How it is tested

Each check below fails CI when it finds a problem, and each was shown to fail on a planted fault before it
was trusted.

- **axe** (WCAG 2.2 A and AA rules) over every docs preview, in the light theme, in both contrast modes:
  `apps/docs/tests/a11y.spec.ts`, on `main` and releases. Any serious or critical violation fails it,
  except the brand-blue exception above, and only in the default mode. Dark is left to the token
  contrast check below: axe's other rules (names, roles, labels) don't depend on the theme.
- **Contrast of the tokens**, which axe can't measure for borders: `packages/sunset-ui/scripts/check-themes.mjs`.
  Rule 4 checks text on every surface (4.5:1) in every theme and mode, rule 5 checks boundaries under
  `contrast="aa"` (3:1), and rule 7 checks text on and in the brand colour under `contrast="aa"` (4.5:1).
- **Lint**: `eslint-plugin-jsx-a11y` (recommended rules) on the shipped components, in `npm run check`.
  Every rule broken on purpose has an inline reason; a reason that no longer silences anything fails.
- **Keyboard**: the interaction suite (`apps/docs/scripts/interactions.mjs`, on `main` and releases) uses
  the keyboard where a check needs it, for example EventCalendar's arrow keys and the Suggestions list.
  Unit tests cover the rest (Escape order in the AssistantPanel, roving focus, names).
- **Names and types**: unit tests check the accessible names components build (Slider thumbs, date
  pickers, calendar days); `AvatarImage` without `alt` warns once in development.

Firefox and Safari are not tested yet: the checks run in Chromium.

## Per component

Every component's page and agent doc (`agents/components/<name>.md`) has an **Accessibility** section: its
roles, its keyboard map and what your app must supply (labels, `alt`, a title). The text lives in
`apps/docs/lib/a11y.ts`; the docs build fails for a component without one.

What your app always supplies:

- A **label** for every field (Label, Field, or `aria-label`), and an `aria-label` for every icon-only button.
- **`alt`** for every image: always pass it to `AvatarImage` (`""` when the name is beside it; leaving it out warns in development); give your own `<img>` in AttachmentMedia one too.
- A **title** for every Dialog, Sheet, Drawer and AlertDialog (visually hidden if it must be).
- **Headings in order**: `CardTitle` is an `h3` by default; set `level` to fit your page.
- **Text for meaning**: say a status in words (a Badge's text, an Alert's title), not only in colour.

## Known exceptions

- **Default contrast**: the two rows in the table above, met by `contrast="aa"`.
- **Clickable Timeline entries** take focus and Enter or Space, but stay `listitem`s so the list keeps its
  structure; a screen reader doesn't call them buttons. Put a Button in the entry if that matters.
- **Calendar days with a count**: axe's label-in-name rule reads the date and the count as one word
  ("76"). The name holds both ("7 December 2026, Monday, 6 slots"), so the a11y spec skips that rule
  for those cells only.
- **Context menus** open from a right-click or the context-menu key over a focusable trigger. Keep every
  action they hold reachable another way too.


# System Updates

Every change to Sunset, release by release, and how new releases reach your app.

## How updates reach your app

### How versions work while Sunset is 0.x

Sunset follows semantic versioning's rules for 0.x releases:

- **A patch release (0.2.0 → 0.2.1)** fixes things. It never breaks your app.
- **A minor release (0.2 → 0.3)** can include breaking changes: a removed prop, a renamed variant, a
  changed default. The changelog lists each one and what to do about it.
- Once Sunset reaches 1.0, only a major release will break things.

### Renovate

This Renovate config, shipped with the package, opens a pull request for every Sunset release, merges
patch releases on its own once your checks pass, and leaves minor and major ones for you to review. Copy
it into your `renovate.json`, or merge its `packageRules` into your existing config:

```json
{
  "$schema": "https://docs.renovatebot.com/renovate-schema.json",
  "extends": ["config:recommended"],
  "packageRules": [
    {
      "description": "@coditas-ai/sunset-ui: always open an update PR, but only auto-merge patch releases while the package is still 0.x. Per semver's own 0.x convention, a 0.1 -> 0.2 minor bump can contain breaking changes (this package's own CONTRIBUTING.md documents the same: removed/renamed exports, props, or variant values are breaking, regardless of which version-number column they land in while pre-1.0). Renovate's default handling of 0.x updateType classification varies by config and shouldn't be relied on implicitly here - this rule is explicit on purpose.",
      "matchPackageNames": ["@coditas-ai/sunset-ui"],
      "matchUpdateTypes": ["patch"],
      "automerge": true,
      "automergeType": "pr"
    },
    {
      "description": "@coditas-ai/sunset-ui: minor and major updates open a PR but never auto-merge, while the package is 0.x - review the changeset/changelog before merging. Once sunset-ui reaches 1.0, revisit this rule (a real minor bump then follows normal semver and may be safe to auto-merge too, at the maintainer's discretion).",
      "matchPackageNames": ["@coditas-ai/sunset-ui"],
      "matchUpdateTypes": ["minor", "major"],
      "automerge": false
    }
  ]
}
```

## Upgrading from 0.16 to 0.17

0.17 is a minor release: new components, props and tokens, nothing removed. Two changes are visible in
every app; check them first, then the rest of the list, then drop the workarounds the new props replace
(each app's gap file names them).

**Two visible changes:**
1. **The Tabs pill is the page grey**, with the selected tab in white, as its docs always said. `tone="accent"` keeps the light-blue pill.
2. **Field and icon-button outlines are lighter**: Input, Textarea, NativeSelect, SelectTrigger, InputGroup, the Combobox input, DatePicker, icon-only secondary Buttons and every Button in a ButtonGroup. They are now below 3:1. To keep every boundary at 3:1 or more (WCAG 2.2 AA), set `contrast="aa"` on your root SunsetProvider; it also darkens text on and in the brand blue to 4.5:1. The blue itself is unchanged. See [Accessibility](/docs/accessibility).

**Also check:**
1. **`CardTitle` is a heading**, an `h3` by default; set `level` to fit your page. Tests that find titles by role now see a heading.
2. **`AvatarImage` without `alt` warns once in development**: pass one (`alt=""` when the name is beside it). A later release will require it in the type.
3. **SidebarProvider adds a skip link** as the first Tab stop ("Skip to content"); keyboard tests that tab into a sidebar meet it first.
4. **TopBar is always 70px tall** (it was 66px without a sidebar trigger); read `--sunset-topbar-height` instead of measuring.
5. **An Input with `type="number"`** has no spin buttons, and the mouse wheel no longer changes a focused value; the arrow keys still step it.
6. **NavigationMenu's current link** has the accent fill and a heavier weight; below 48rem the list scrolls sideways.
7. **InputGroupButton `size="icon-sm"`** (and ComposerAction, ComposerSubmitButton) is 32×32, as documented; it was 32×28.
8. **Composer is no longer experimental.** Enter no longer sends while an input method is composing.

**New components:** **Banner** (a full-width notice for the top of a page), **Text**, **InlineCode**, **CopyableText**, **ColorSwatch** and **ColorSwatchGroup**, **MonthRangePicker**, **DropdownMenuSearch**.

**New tokens:** a palette (`--sunset-palette-<hue>-<step>`), elevation (`--sunset-elevation-0` to `-4`), stacking layers (`--sunset-z-*`), a type scale (`--sunset-text-<role>`), sizes (`--sunset-topbar-height`, `--sunset-card-padding`, `--sunset-item-padding-x`), `--sunset-card-fill` at the root, `--sunset-primary-text`, the `-aa` boundary and text tokens, and `tokens.css` for documents without a SunsetProvider.

**New, by component:**
- **SunsetProvider:** `contrast` (`"default"`, `"aa"`); type `SunsetContrast`.
- **Tabs:** `fill`, `bare`. **TabsList:** `size="comfortable"`, `end`, `dividers`, `sticky`. **TabsTrigger:** `square`. **TabsContent:** `keepMounted`.
- **Card:** `href`, `attention`, `as`, `floating="bottom-right"`. **CardTitle:** `href`, `truncate`, `level`. **CardFooter:** `justify`. **Collapsible:** `maxHeight`. **CollapsibleTrigger:** `row`. **StatCard:** `action`, `rows`.
- **AccordionTrigger:** `icon`.
- **Grid:** `rail`, `railWidth`. **GridItem:** `sticky`, `scrollbar`. **ScrollArea / SidebarInset:** `scrollbar="hidden"`. **Page / Section:** `width`; Page `padded`. **PageState:** `compact`. **TopBar:** `title`, `date`, `status`, and it works without a SidebarProvider.
- **FieldLegend:** `required`. **InputGroup:** `variant="filled"`. **Input:** `success`, `align`, `mono`, `icon`, `iconEnd`. **Textarea:** `counter`, `maxHeight`. **SelectItem:** `icon`, `description`. **SelectTrigger:** `wrap`, `success`. **ComboboxInput:** `icon`. **ComboboxChips:** `singleLine`. **RadioGroup:** `readOnly`. **DatePicker / DateRangePicker:** `footer`, `open`, `onOpenChange`; their props types are exported.
- **Dropzone:** `action`, `compact`, `fill`, `preview`. **Empty:** `variant="dashed"`. **EmptyTitle:** `size="lg"`. **EmptyMedia / ItemMedia:** `tone`. **Item:** `nowrap`, `variant="dashed"`. **ItemDescription:** `lines`. **ListRow:** `href`.
- **Button:** `size="compact"` and `"comfortable"`, `wrap`, `variant="link-muted"` and `"link-destructive"`, `unavailable`, `trailing`. **ToggleGroup:** `overflow`. **DropdownMenuContent:** `maxHeight`. **DropdownMenuCheckboxItem:** `keepOpen`. **SidebarMenuButton:** `expandable`. **SidebarProvider:** `persist` takes a cookie name. **CommandDialog:** `closeOnSelect`.
- **Alert:** `shape="card"`, `href`. **AlertTitle:** `size="lg"`, `label`. **Spinner:** `size`, `label`. **Progress:** `variant="circular"`, `target`. **Avatar:** `size="xl"`. **AvatarBadge:** `status`. **Toaster:** `width`.
- **DescriptionList:** `layout="split"`, `columns`, `dividers`. **DescriptionItem:** `muted`. **Stepper:** `numbered`. **Step:** `viewing`. **ShareBar:** `format`, a `destructive` tone. **TableRow:** `highlight`. **EventCalendar:** `view="day"`. **Calendar:** `fill`. **CalendarCard:** `refreshable`, `range`. **CarouselItem:** `width`.
- **Composer:** `submitOn`, `shadow`. **ComposerTextarea:** `rows`. **ComposerSubmitButton:** `label`.

## Upgrading from 0.15 to 0.16

0.16 is a minor release: new components and props, nothing removed. Most apps need no edits; check these
three things, then drop the workarounds the new parts replace (each app's gap file names them).

**Check:**
1. **AuthSplit is 50/50 on wide screens** (1024px and up); the wall took 60% before.
2. **Calendar without a `mode`** shows `markers` and `counts` now, and its dates are sized and centred like a picking calendar's.
3. **Combobox keep-open recipe from 0.15:** it kept the list open but still cleared the typed text. Use the new `keepOpen` and `keepSearch` props instead.

**New components:** **EventCalendar** (month grid with event pills, week with an hour axis), **FlowDiagram** and **FlowDiagramMini**, **CodeBlock**, **Tree** and **TreeItem**, **FilterChip**, **RatingGroup**, **YearPicker**, **NotificationRow**.

**New, by component:**
- **TimelineItem:** `collapsible`, `defaultOpen`; a nested Timeline keeps its own line.
- **Table:** `mutedHeader`. **StatCardRow:** `arrows`, `minTileWidth` (`200`, `250`).
- **SidebarBrand:** `description`. **Tabs:** `variant="nav"` and **TabsLabel**. **ItemGroup:** `label`. **ListRow:** `leadingChip`. **Card:** `variant="outline"`.
- **TooltipContent:** `variant="light"`. **PopoverContent:** `flush`. **Combobox:** `keepOpen`, `keepSearch`.
- **Chart** (fix): axis numbers use the muted text colour again.

## Upgrading from 0.14 to 0.15

0.15 is a minor release: new props and parts, nothing removed. Most apps need no edits; check these four
things, then drop the workarounds the new props replace (each app's gap file names them).

**Check:**
1. **Sheet `size="sm"` is 360px** (it was 320px).
2. **Table sets `border-collapse: collapse` itself.** In an app without Tailwind's preflight, row dividers now show.
3. **DataTablePager's range uses an en dash** ("1–10 of 124"); update tests that read "1-10".
4. **StatCard's supporting line wraps** instead of being cut with an ellipsis.

**New, by component:**
- **Table:** `stickyHeader`, `stickyFirstColumn`, `stickyLastColumn`, `maxHeight`, `density` (`compact`, `default`, `comfortable`), `striped`. **TableHead / TableCell:** `width`, `minWidth`, `maxWidth`, `truncate`; TableCell `wrap` and `verticalAlign` (also on TableRow). **TableRow:** `detail`, `expanded`, `defaultExpanded`, `onExpandedChange`, with the new **TableExpandButton**. **DataTablePager:** `label`, `pageNumbers`, `inset`.
- **DialogContent:** `size="xl"` and `"full"`, `height`, `closeDisabled`. **Dialog / Sheet:** `confirmDiscard` notices Select, Combobox, Checkbox, Switch, RadioGroup, Slider, DatePicker and Dropzone, resets on reopen, and works on Sheet. **AlertDialogContent:** `size="md"`. **SheetFooter:** `layout="row"`. **PopoverContent:** `size` (`default`, `md`, `lg`).
- **AuthSplit:** `footer`, `errorTitle`; `description` and `error` take markup; a logo in `brand`.
- **Badge:** `dot`, `onRemove`, `removeLabel`, variants `orange`, `teal`, `pink`, `outline`, `size="count"`. Types `BadgeProps` and `AlertProps`.
- **StatCard:** `tone`, `progress`, `href`, `target`, `onClick`, `loading`, `iconPlacement`, `iconSize`. **StatCardRow:** `wrap`.
- **SidebarBrand:** `logo`, `collapsedLogo`, `href`, `themeToggle`. **PageHeader:** `back`, `eyebrow`, `badge`, `meta`. **Section:** `title`, `action`.
- **TooltipContent:** `size="lg"`; every tooltip wraps long words and keeps line breaks. **TimelineItem:** `tone`, `current`, `onClick`. **Calendar:** `markers`, `counts`. **ComboboxChips:** `maxChips`; new **ComboboxSelectAll**.
- **Button:** variants `primary-outline` and `outline-destructive`, `pressed`. **DatePicker / DateRangePicker:** `format`, `clearable`, `markers`, `counts`. **Dropzone:** `invalid`. **Field** links its label, description and error to the control by itself.

## Upgrading to 0.14.2

Nothing to edit. 0.14.2 fixes regressions the apps found in 0.14.x, so you can delete these
workarounds: CSS that recoloured sidebar link rows or the AuthSplit wall text back (base.css no longer
matches any Sunset part, whatever layer you import it into); wrappers that covered the strips above a
Dialog's header and below its footer, or pushed its footer off a description; ShareBar warning colours;
TooltipTrigger merge onto a wrapper element; rules that hid SidebarInset's bottom fade or its scrollbar;
Switch track padding; ToggleGroup pressed fills; padding added for focus rings in SheetBody and
ScrollArea. Check: the pressed Toggle and ToggleGroup item is now a light primary tint, and ScrollArea's
content sits 4px in from its edge.

## Upgrading to 0.14.1

Nothing to edit, but check screens that still carry your old brand. Inside `SunsetProvider`, every
button is now flat (your own lose their gradients) and the provider's area always shows Sunset's
background. With `canvas`, `<html>` and `<body>` do too, over your own colour and gradients. Outside
the provider nothing changes. To keep an old look for now, move that part outside the provider or
give the provider `background={false}` (which turns off the background, not the flat buttons).

## Upgrading from 0.13 to 0.14

0.14 is a minor release with breaking changes. Most apps need two edits; the rest is checking how
screens look.

1. **Remove `size` from fields.** `Input`, `SelectTrigger`, `NativeSelect`, `InputGroup` and
   `ComboboxInput` no longer take `size`: every field is 40px. TypeScript flags each place; delete the
   prop. Check rows that lined a field up with a small button: buttons beside a field are `medium` (40px).
2. **Check `base.css` on screens you haven't migrated.** It is now in the `base` cascade layer, so your
   own CSS wins over it everywhere. In a Tailwind 3 app, Tailwind's preflight now wins too: plain
   headings and links look as they do in the rest of your app. To keep it off a legacy screen entirely,
   add `data-sunset-base="off"` to an element around it, and delete any overrides you wrote to beat it.
3. **Warning is pink.** Warning badges, alerts, card and table tones, progress and stepper states change
   from olive to pink. If your own CSS hard-coded the old olive next to them, read
   `--sunset-status-warning` (and its `-foreground`, `-subtle`, `-subtle-foreground`) instead.
4. **Primary fills are flat.** Nothing to change; anything of yours that read
   `--sunset-gradient-primary` now gets the flat colour.
5. **Use the `default` theme.** If you import `themes/lime.css`, `outfit.css` or `violet.css`, remove
   the import: those are internal from 0.14.
6. **Drop workarounds 0.14 makes unneeded:**
   - a `Dialog` you widened or made scroll with your own wrapper: use `size` and let it scroll;
   - a wrapper that let a Combobox list scroll inside a Dialog or Sheet;
   - an `AlertDialog` you rebuilt to keep it open while deleting: `closeOnClick={false}` and `loading`;
   - a Tooltip workaround for a disabled Button, or for text or an icon (`TooltipTrigger merge`);
   - shims and a `SunsetProvider` wrapper you added only so closed Selects, Tooltips, DropdownMenus and
     Tabs render in unit tests;
   - your own `h1` or `main` around `AuthSplit`;
   - a height you forced on `Skeleton` (give its wrapper the size).
7. **Optional: import one component at a time.** `@coditas-ai/sunset-ui/button` and the like, to keep a
   Next.js App Router page small.

Every change, with its tags, is in the changelog below and in `CHANGELOG.md` in the package.


# MCP server

An MCP server for coding agents (Claude Code, Cursor and others) working in an app that uses Sunset. Instead of reading every doc up front, the agent looks up what it needs while it works, and lints the code it writes before handing it back. The server reads the copy of `@coditas-ai/sunset-ui` your app has installed, so the agent sees the docs for your version.

It's private: it isn't published to the registry. Run it from a checkout of the Sunset repository, as below.

## Tools

Every tool only reads; none changes a file.

| Tool | What the agent gets |
|---|---|
| `list_components` | Every component and page template, one line each |
| `get_component_doc` | One component's or template's doc: import, props, examples (`name`: `Button` or `data-table`) |
| `get_tokens` | The design tokens and the rules for reading them; `group` for one section (`radius`, `motion`) |
| `get_rules` | The rules in full (`agents/rules.md`) |
| `search_patterns` | The examples that best match a query (`"confirm delete"`), with their code |
| `validate_snippet` | Sunset's lint rules (`@coditas-ai/sunset-ui/eslint`) run on a `.tsx` file: each problem and its line |

## Set it up in Claude Code

Needs `@coditas-ai/sunset-ui` 0.18 or later in the app (the lint rules came in 0.18).

1. In a checkout of the Sunset repository, install the server's dependencies once:

   ```sh
   cd packages/sunset-mcp && npm ci
   ```

2. In your app's folder (Claude Code starts the server there, and it finds the installed package from that folder):

   ```sh
   claude mcp add sunset -- node /path/to/sunset-ui/packages/sunset-mcp/src/server.js
   ```

   Add `--scope project` to write it to the app's `.mcp.json` and share it with the team.

3. Check it with `claude mcp list`, or `/mcp` inside a session.

When the package isn't in the app's own `node_modules` (a monorepo where Claude Code starts in another folder), say where it is:

```sh
claude mcp add sunset -e SUNSET_UI_DIR=/path/to/app/node_modules/@coditas-ai/sunset-ui -- node /path/to/sunset-ui/packages/sunset-mcp/src/server.js
```

Other MCP clients take the same command: `node /path/to/sunset-ui/packages/sunset-mcp/src/server.js` over stdio, with `SUNSET_UI_DIR` when needed.

## When to use it

- **With the server:** the agent fetches only the docs a task needs, and can check its own code against Sunset's rules before you see it.
- **Without it:** point the agent at `node_modules/@coditas-ai/sunset-ui/llms.txt` (see Getting Started), and add the lint rules to your ESLint config so the same checks run in your editor and CI.

Both work. How much the server helps is measured by the evals' condition D (the same 30 tasks, with only these tools): see [Evals](/docs/agents/evals). No run has been recorded yet.


# Roadmap & Requests

What's coming to Sunset, and how to ask for something.

## Asking for something, or reporting a bug

Fill in the **[Sunset request form](https://forms.gle/CDDGwNeMXHQZkq1UA)** and choose the type: bug, new variant, new
component, or question. For a bug, include the component, the version, what you tried, what you
expected and what happened.




