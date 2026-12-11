# AGENTS.md

This app's interface is built with Sunset, Coditas's sealed React component library (@coditas-ai/sunset-ui).

## Before writing UI code

1. Read node_modules/@coditas-ai/sunset-ui/agents/global.md.
2. Then read node_modules/@coditas-ai/sunset-ui/agents/rules.md, and follow every rule in it.
3. For a component, read node_modules/@coditas-ai/sunset-ui/agents/components/<component>.md (agents/components/index.md lists them).

The docs site is private to Coditas: read the installed package, never the site.

## The rules, in one line each

- Sunset components cannot be restyled; never pass className, style, asChild or render.
- Use layout props or your own wrapper elements for layout.
- Everything must be inside SunsetProvider.
- Picture icons use weight="duotone". Glyphs (check, minus, plus, x, carets, arrows, chevrons, dots, spinner) use the default weight. Sunset gives every Phosphor icon the bold line.
- Dialog (centred) to confirm, for a one-step create or edit form of any length (`size` md/lg for a wide one; a tall one scrolls with its title and buttons in view), a blocking decision or a one-item preview; a drawer (side Sheet) for list-row detail, filters and settings, or a side task, never a create or edit form; a multi-step form gets its own page. Inside a dialog: no decorative hints or info alerts, but a field description for a needed format or limit, and one destructive Alert for an error the action returned, are fine. Never a drawer on a drawer or a dialog on a dialog; a dialog on a drawer is fine.
- Gaps between blocks in the content area are 12px. Never set your own gap: Grid, StatCardRow, a row Stack of cards, Page, Section and SidebarInset already use it.
- Cards in a GridItem or a row Stack share the row's height (CardFooter at the bottom) and, in a Stack, its width. A CardContent with a Table or a list of ListRows/Items stops at 480px with Show all. Don't set card heights or widths yourself.
- Never copy Sunset source into an app or fetch component code from upstream vendors — install the package (@coditas-ai/sunset-ui).
