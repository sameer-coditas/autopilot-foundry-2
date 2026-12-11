---
name: global.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/global.md.

# Sunset UI

> Coditas's sealed React component library, @coditas-ai/sunset-ui 0.18.0. Start here.

Every file below is in the installed package, under `node_modules/@coditas-ai/sunset-ui/`. The docs site is private to Coditas, so read these instead.

## The rules, in one line each

- Sunset components cannot be restyled; never pass className, style, asChild or render.
- Use layout props or your own wrapper elements for layout.
- Everything must be inside SunsetProvider.
- Picture icons use weight="duotone". Glyphs (check, minus, plus, x, carets, arrows, chevrons, dots, spinner) use the default weight. Sunset gives every Phosphor icon the bold line.
- Dialog (centred) to confirm, for a one-step create or edit form of any length (`size` md/lg for a wide one; a tall one scrolls with its title and buttons in view), a blocking decision or a one-item preview; a drawer (side Sheet) for list-row detail, filters and settings, or a side task, never a create or edit form; a multi-step form gets its own page. Inside a dialog: no decorative hints or info alerts, but a field description for a needed format or limit, and one destructive Alert for an error the action returned, are fine. Never a drawer on a drawer or a dialog on a dialog; a dialog on a drawer is fine.
- Gaps between blocks in the content area are 12px. Never set your own gap: Grid, StatCardRow, a row Stack of cards, Page, Section and SidebarInset already use it.
- Cards in a GridItem or a row Stack share the row's height (CardFooter at the bottom) and, in a Stack, its width. A CardContent with a Table or a list of ListRows/Items stops at 480px with Show all. Don't set card heights or widths yourself.
- Never copy Sunset source into an app or fetch component code from upstream vendors — install the package (@coditas-ai/sunset-ui).

Before writing Sunset code, read agents/rules.md: the rules in full.

## Files

- agents/global.md: this file.
- agents/setup.md: setting Sunset up in an app: the default theme always, nothing to ask.
- agents/motion.md: how to animate beside Sunset (tokens, enter and exit, reduced motion).
- agents/icons.md: which icon, which weight and size, the AI icons and illustrations.
- agents/voice.md: building a voice turn (VoiceComposer, turn-taking, barge-in, errors, confirmation).
- agents/rules.md: the rules in full (styling policy, exceptions, variables, SunsetProvider, layout, dialog or drawer, common mistakes, lint rules).
- agents/components/<component>.md: one file per component, 107 of them; agents/components/index.md lists them.
- agents/templates/<template>.md: one file per template (a whole screen, such as a sign-in page), 2 of them. Templates are not components: use one when the screen is what you need.
- agents/templates/assistant-panel.md: the AI assistant docked beside the page; in an app shell, turn it on with `assistant` on SidebarProvider.
- agents/sunset-full.md: every guide and component in one file.
- agents/a2ui.md: drawing an A2UI (spec v0.9) surface from the fixed catalog of Sunset parts, with `SunsetSurface` from `@coditas-ai/sunset-ui/a2ui`. Experimental, client-only.
- tokens.md and tokens.json: the colour, font, gradient and radius variables, and the themes (tokens.json is W3C Design Tokens).

## Not available yet

Planned docs pages that don't exist yet. Don't assume anything about them.

- Foundations › Elevation: not available yet.
- Foundations › Grid & Layout: not available yet.
- Foundations › Spacing: not available yet.
- Blocks: not available yet.
