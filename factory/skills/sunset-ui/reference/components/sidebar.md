---
name: components/sidebar.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/sidebar.md.

# Sidebar

An app's side navigation: collapsible, with groups, menus and a mobile sheet.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Sidebar, SidebarBrand, SidebarContent, SidebarFooter, SidebarGroup, SidebarGroupAction, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- `Sidebar`, `SidebarMenuButton`, `SidebarMenuSub`, `SidebarSearch`, `SidebarUser` render into a portal: SunsetProvider's own container, so its theme and styles apply. Outside SunsetProvider, this throws in development.
- useSidebar must be used within a SidebarProvider.

## Accessibility

- **Roles:** `nav` landmarks for its menus, a skip link, and SidebarInset as `main`.
- **Keyboard:** The first Tab reaches "Skip to content" (Enter jumps to main); Tab moves through the items; the trigger toggles it; Cmd/Ctrl+B toggles it.
- **Notes:** Collapsed to icons, an item's `tooltip` text is its name; give one to every item. The items are links and buttons in a list, so Tab (not the arrow keys) moves between them; an `expandable` parent row is a button with `aria-expanded`, Enter or Space opens it.

## Default

SidebarProvider holds the open state; the sidebar collapses to icons (`collapsible="icon"`) or off the screen. On a phone it opens as a sheet. The collapse toggle always lives in the sidebar (its `SidebarHeader`); never put a `SidebarTrigger` outside it, except on phones (your own trigger opens the sheet) and with `collapsible="offcanvas"` (the top bar's toggle, since the sidebar is gone).

```tsx
import { GearIcon, HouseIcon, PlusIcon, TrayIcon } from "@phosphor-icons/react/ssr"
import {
  DropdownMenuItem,
  DropdownMenuSeparator,
  Sidebar,
  SidebarBrand,
  SidebarContent,
  SidebarGroup,
  SidebarGroupAction,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarInset,
  SidebarMenu,
  SidebarMenuBadge,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarNav,
  SidebarProvider,
  SidebarUser,
} from "@coditas-ai/sunset-ui"

export default function SidebarDefault() {
  return (
    <SidebarProvider>
      <Sidebar collapsible="icon">
        <SidebarContent>
          <SidebarHeader>
            <SidebarBrand name="Sunset" />
          </SidebarHeader>
          <SidebarNav>
            <SidebarGroup>
              <SidebarGroupLabel>Workspace</SidebarGroupLabel>
              <SidebarGroupAction aria-label="Add project"><PlusIcon /></SidebarGroupAction>
              <SidebarGroupContent>
                <SidebarMenu>
                  <SidebarMenuItem>
                    <SidebarMenuButton href="#home" isActive tooltip="Home"><HouseIcon weight="duotone" /><span>Home</span></SidebarMenuButton>
                  </SidebarMenuItem>
                  <SidebarMenuItem>
                    <SidebarMenuButton href="#inbox" tooltip="Inbox"><TrayIcon weight="duotone" /><span>Inbox</span></SidebarMenuButton>
                    <SidebarMenuBadge>4</SidebarMenuBadge>
                  </SidebarMenuItem>
                </SidebarMenu>
              </SidebarGroupContent>
            </SidebarGroup>
            <SidebarGroup>
              <SidebarGroupLabel>Administration</SidebarGroupLabel>
              <SidebarGroupContent>
                <SidebarMenu>
                  <SidebarMenuItem>
                    <SidebarMenuButton href="#settings" tooltip="Settings"><GearIcon weight="duotone" /><span>Settings</span></SidebarMenuButton>
                  </SidebarMenuItem>
                </SidebarMenu>
              </SidebarGroupContent>
            </SidebarGroup>
          </SidebarNav>
          <SidebarGroup>
            <SidebarUser name="Asha Rao" subtitle="Administrator">
              <DropdownMenuItem>My settings</DropdownMenuItem>
              <DropdownMenuSeparator />
              <DropdownMenuItem>Sign out</DropdownMenuItem>
            </SidebarUser>
          </SidebarGroup>
        </SidebarContent>
      </Sidebar>
      <SidebarInset>
        <div style={{ padding: "var(--sunset-space-3)" }}>
          <p>Page content. The toggle in the sidebar header collapses it to icons.</p>
        </div>
      </SidebarInset>
    </SidebarProvider>
  )
}
```

#### Sidebar

| Prop | Type | Default | Description |
|---|---|---|---|
| `collapsible?` | `"icon" \| "none" \| "offcanvas"` | `"offcanvas"` | What collapsing does on desktop: `offcanvas` slides it fully off screen; `icon` shrinks it to a 56px icon rail; `none` makes it permanent. With `none` it also never becomes a sheet on mobile: it stays in the page at every width. Below 768px, `offcanvas` and `icon` both become a sheet. |
| `mobileDescription?` | `string` | `"Displays the mobile sidebar."` | The mobile sheet's description, read by screen readers and not shown. |
| `mobileTitle?` | `string` | `"Sidebar"` | The mobile sheet's title, read by screen readers and not shown. |
| `side?` | `"left" \| "right"` | `"left"` | Which edge of the screen the sidebar sits on, on desktop and as a mobile sheet. |
| `variant?` | `"floating" \| "inset" \| "sidebar"` | `"sidebar"` | `sidebar`: flush with the screen edge, with a border. `floating`: inset 8px as a rounded, shadowed panel. `inset`: inset 8px, and the page content (SidebarInset) becomes a rounded, shadowed card beside it. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarFooter

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarGroupAction

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarGroupContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarGroupLabel

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarHeader

The top of the sidebar: the sidebar's collapse toggle first, then your app name or logo (see `SidebarBrand`). On the icon rail only the toggle shows.

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarInput

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"center" \| "start"` | `"start"` | `center` centres the text, for a short code or a quantity. |
| `icon?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | An icon inside the field before the text, such as a search glass. Decorative: hidden from screen readers. |
| `iconEnd?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | An icon inside the field after the text. Decorative: hidden from screen readers. |
| `mono?` | `boolean` | `false` | The code font, for IDs, keys and codes. |
| `success?` | `boolean` | `false` | A green border once the value is checked and accepted (an error uses `aria-invalid`). |
| `variant?` | `"default" \| "quiet"` | `"default"` | "default" has a visible border; "quiet" has no border or fill until hover or focus, e.g. for an editable table cell. |
| … | | | Plus 307 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarInset

| Prop | Type | Default | Description |
|---|---|---|---|
| `scrollbar?` | `"auto" \| "hidden"` | `"auto"` | `hidden` hides the page's scrollbar; the page still scrolls. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarMenu

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarMenuAction

| Prop | Type | Default | Description |
|---|---|---|---|
| `showOnHover?` | `boolean` | `false` | On desktop, hide the action until its menu item is hovered or focused, or its own menu is open. Always visible on mobile. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarMenuBadge

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarMenuItem

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 279 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarMenuSkeleton

| Prop | Type | Default | Description |
|---|---|---|---|
| `showIcon?` | `boolean` | `false` | Add a 16px icon placeholder before the text placeholder. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarMenuSub

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarMenuSubButton

| Prop | Type | Default | Description |
|---|---|---|---|
| `isActive?` | `boolean` | `false` | Mark this as the current item: accent background, and `aria-current="page"` for screen readers (as PaginationLink does). |
| `size?` | `"md" \| "sm"` | `"md"` | Text size: `md` 14px, `sm` 12px. Both are 28px tall. |
| … | | | Plus 286 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarMenuSubItem

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 279 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarRail

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarSearch

The sidebar's one search entry: a menu button that opens a Command palette (its children: CommandInput, CommandList, …). Cmd/Ctrl+K opens it too. In the icon rail only the search icon shows. Picking an item closes it (VENDR-G078).

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |

#### SidebarSeparator

| Prop | Type | Default | Description |
|---|---|---|---|
| `decorative?` | `boolean` | — | Whether or not the component is purely decorative. When true, accessibility-related attributes are updated so that that the rendered element is removed from the accessibility tree. |
| `orientation?` | `"horizontal" \| "vertical"` | — | Either `vertical` or `horizontal`. Defaults to `horizontal`. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarTrigger

| Prop | Type | Default | Description |
|---|---|---|---|
| `fullWidth?` | `boolean` | — | Stretch to fill the width of its container. |
| `href?` | `string` | — | Render an `<a>` instead of a `<button>`, e.g. for a Button used as a link. |
| `loading?` | `boolean` | `false` | Shows a spinner in place of the label and ignores clicks. The button keeps its width, so nothing around it moves. |
| `noHover?` | `boolean` | — | Suppress hover feedback entirely — for controls that shouldn't visually react on hover. |
| `pressed?` | `boolean` | — | For a button that toggles something on and off (a filter, Bold): `true` shows it pressed (a light primary tint) and sets `aria-pressed`; `false` sets `aria-pressed="false"`. Leave it out for an ordinary button (PMS2-G009). |
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"small"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `square?` | `boolean` | — | Equal width/height for that size, no horizontal padding — an icon-only button. |
| `target?` | `string` | — | Where to open the link (e.g. `"_blank"`). Only meaningful together with `href`. |
| `trailing?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | At the end of the button, after the label: a count, a shortcut, a chevron. The label then starts at the left and this sits at the right: with `fullWidth`, a menu-like row. |
| `unavailable?` | `boolean` | `false` | Looks unavailable (faded, `aria-disabled`) but still takes clicks and focus: for an action that explains on click why it can't run yet ("Add a source first"). Use `disabled` when it should do nothing. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"ghost"` | Visual style, as for Button's `variant`. |
| `wrap?` | `boolean` | `false` | Lets a long label take more lines (the button grows) instead of staying on one. |
| … | | | Plus 287 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### useIsMobile

```ts
() => boolean
```

#### useCanvasScrollReset

Scrolls the page canvas (`SidebarInset`) back to the top when `key` changes, for example the pathname: the canvas scrolls inside itself, so the router's own scroll-to-top doesn't reach it. A page address with a #section is left where it is.

```ts
(key: unknown) => void
```

#### useSidebar

```ts
() => SidebarContextProps
```

## Menu button variants

`variant="highlighted"` is always filled, for one prominent action such as New chat; `outline` adds a 1px outline; `size` sets the height.

```tsx
import { PlusIcon } from "@phosphor-icons/react/ssr"
import { Sidebar, SidebarContent, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarProvider } from "@coditas-ai/sunset-ui"

export default function SidebarVariants() {
  return (
    <SidebarProvider>
      <Sidebar collapsible="none">
        <SidebarContent>
          <SidebarMenu>
            <SidebarMenuItem>
              <SidebarMenuButton variant="highlighted"><PlusIcon /> New chat</SidebarMenuButton>
            </SidebarMenuItem>
            <SidebarMenuItem>
              <SidebarMenuButton>Default</SidebarMenuButton>
            </SidebarMenuItem>
            <SidebarMenuItem>
              <SidebarMenuButton variant="outline">Outline</SidebarMenuButton>
            </SidebarMenuItem>
            <SidebarMenuItem>
              <SidebarMenuButton size="lg">Large, room for two lines</SidebarMenuButton>
            </SidebarMenuItem>
          </SidebarMenu>
        </SidebarContent>
      </Sidebar>
    </SidebarProvider>
  )
}
```

#### SidebarMenuButton

| Prop | Type | Default | Description |
|---|---|---|---|
| `expandable?` | `boolean` | `false` | A parent row whose child pages open under it: a chevron at the end turns as it opens. Put the button in a CollapsibleTrigger, and its SidebarMenuSub in the CollapsibleContent (LNDOV-G018). |
| `href?` | `string` | — | Make this a link to `href` instead of a button. It goes through the SunsetProvider `navigate` adapter like every other Sunset link, and on mobile the sheet closes when it's clicked. |
| `isActive?` | `boolean` | `false` | Mark this as the current item: accent background, medium weight, and `aria-current="page"` for screen readers (as PaginationLink does). |
| `size?` | `"default" \| "lg" \| "sm"` | `"default"` | Height: `sm` 28px with 12px text, `default` 32px, `lg` 48px (room for two lines). |
| `tooltip?` | `string \| (Sealed<TooltipContentProps & RefAttributes<HTMLDivElement>> & { size?: "default" \| "lg" \| undefined; variant?: "light" \| ... 1 more ... \| undefined; })` | — | Tooltip shown to the right of the button, as text or TooltipContent props. It only appears while the desktop sidebar is collapsed (so the label is hidden), never when expanded or on mobile. |
| `variant?` | `"default" \| "highlighted" \| "outline"` | `"default"` | `default` is plain until hovered; `outline` adds a 1px outline; `highlighted` is always filled with the sidebar's primary colour (e.g. a "New chat" button). |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Width

`width`, `widthIcon` and `widthMobile` on SidebarProvider set the expanded, collapsed and mobile widths, as any CSS length.

```tsx
import { HouseIcon } from "@phosphor-icons/react/ssr"
import { Sidebar, SidebarContent, SidebarHeader, SidebarInset, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarProvider } from "@coditas-ai/sunset-ui"

export default function SidebarWidth() {
  return (
    <SidebarProvider width="12rem" widthIcon="4rem" widthMobile="18rem">
      <Sidebar collapsible="icon">
        <SidebarHeader />
        <SidebarContent>
          <SidebarMenu>
            <SidebarMenuItem>
              <SidebarMenuButton tooltip="Home"><HouseIcon weight="duotone" /> A 12rem sidebar</SidebarMenuButton>
            </SidebarMenuItem>
          </SidebarMenu>
        </SidebarContent>
      </Sidebar>
      <SidebarInset>
        <div style={{ padding: "var(--sunset-space-3)" }}>
          <p>Collapsed, it&apos;s 4rem wide; on a phone, the sheet is 18rem.</p>
        </div>
      </SidebarInset>
    </SidebarProvider>
  )
}
```

#### SidebarProvider

| Prop | Type | Default | Description |
|---|---|---|---|
| `assistant?` | `false \| AssistantOptions` | — | Turns on the AI assistant: an "Assistant" button in the `TopBar` and a chat card docked beside the page (after `SidebarInset`) that the page makes room for. Give it `onAsk`, which returns the answer; it takes the other `AssistantPanel` props too (`suggestions`, `placeholder`, `title`, `renderCitation`, `onRate`, …). Without `onAsk`, or with `false`, there is no button and no panel. Not shown below 768px. With a `collapsible="icon"` sidebar, opening the card at 1440px or narrower folds the sidebar to its rail (the fold is never saved), and expanding the sidebar closes the card. |
| `defaultOpen?` | `boolean` | `true` | Whether the desktop sidebar starts expanded, when `open` isn't controlled. |
| `enableKeyboardShortcut?` | `boolean` | `false` | Register the Cmd/Ctrl+B shortcut to toggle the sidebar. |
| `onOpenChange?` | `(open: boolean) => void` | — | Called with the new expanded state whenever the desktop sidebar is toggled. Not called for the mobile sheet. |
| `open?` | `boolean` | — | Controls whether the desktop sidebar is expanded. Pair with `onOpenChange`: set without it, the sidebar can't be toggled. The mobile sidebar (a sheet) keeps its own state and ignores this. |
| `persist?` | `string \| boolean` | `false` | Persist open/collapsed state to a cookie across reloads. A string is the cookie's name, for two apps on one domain that shouldn't share it. |
| `width?` | `string` | `"15rem" (240px)` | Expanded desktop width, any CSS length. |
| `widthIcon?` | `string` | — | Collapsed ("icon") width, any CSS length. Default: "3.5rem" (56px). |
| `widthMobile?` | `string` | `"18rem"` | Width of the mobile sheet, any CSS length. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## App shell

The full sidebar (brand, search button, sections and `SidebarUser` as the account menu), a top bar with a breadcrumb, and a page of cards on the page canvas. SidebarSearch opens its children as a command palette, and ⌘K opens it too.

```tsx
import { FolderIcon, GearIcon, HouseIcon } from "@phosphor-icons/react/ssr"
import {
  Badge,
  Breadcrumb,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
  Button,
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
  CommandGroup,
  CommandInput,
  CommandItem,
  CommandList,
  DropdownMenuItem,
  DropdownMenuSeparator,
  Grid,
  GridItem,
  Page,
  PageHeader,
  Section,
  Sidebar,
  SidebarBrand,
  SidebarContent,
  SidebarGroup,
  SidebarGroupContent,
  SidebarGroupLabel,
  SidebarHeader,
  SidebarInset,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarNav,
  SidebarProvider,
  SidebarSearch,
  SidebarUser,
  TopBar,
} from "@coditas-ai/sunset-ui"

export default function SidebarAppShell() {
  return (
    <SidebarProvider>
      <Sidebar collapsible="icon">
        <SidebarContent>
          <SidebarHeader>
            <SidebarBrand name="Sunset" />
          </SidebarHeader>
          <SidebarNav>
            <SidebarGroup>
              <SidebarGroupContent>
                <SidebarSearch>
                  <CommandInput placeholder="Search pages…" />
                  <CommandList>
                    <CommandGroup heading="Pages">
                      <CommandItem>Overview</CommandItem>
                      <CommandItem>Projects</CommandItem>
                      <CommandItem>Settings</CommandItem>
                    </CommandGroup>
                  </CommandList>
                </SidebarSearch>
              </SidebarGroupContent>
            </SidebarGroup>
            <SidebarGroup>
              <SidebarGroupLabel>Workspace</SidebarGroupLabel>
              <SidebarGroupContent>
                <SidebarMenu>
                  <SidebarMenuItem>
                    <SidebarMenuButton href="#overview" isActive tooltip="Overview"><HouseIcon weight="duotone" /><span>Overview</span></SidebarMenuButton>
                  </SidebarMenuItem>
                  <SidebarMenuItem>
                    <SidebarMenuButton href="#projects" tooltip="Projects"><FolderIcon weight="duotone" /><span>Projects</span></SidebarMenuButton>
                  </SidebarMenuItem>
                  <SidebarMenuItem>
                    <SidebarMenuButton href="#settings" tooltip="Settings"><GearIcon weight="duotone" /><span>Settings</span></SidebarMenuButton>
                  </SidebarMenuItem>
                </SidebarMenu>
              </SidebarGroupContent>
            </SidebarGroup>
          </SidebarNav>
          <SidebarGroup>
            <SidebarUser name="Asha Rao" subtitle="asha@example.com">
              <DropdownMenuItem>Profile</DropdownMenuItem>
              <DropdownMenuSeparator />
              <DropdownMenuItem>Sign out</DropdownMenuItem>
            </SidebarUser>
          </SidebarGroup>
        </SidebarContent>
      </Sidebar>
      <SidebarInset>
        <TopBar
          breadcrumb={
            <Breadcrumb>
              <BreadcrumbList>
                <BreadcrumbItem><BreadcrumbLink href="#workspace">Workspace</BreadcrumbLink></BreadcrumbItem>
                <BreadcrumbSeparator />
                <BreadcrumbItem><BreadcrumbPage>Overview</BreadcrumbPage></BreadcrumbItem>
              </BreadcrumbList>
            </Breadcrumb>
          }
        />
        <PageHeader title="Overview" description="Your projects and what changed today." actions={<Button>New project</Button>} />
        <Page>
          <Section>
            <Grid>
              {["Atlas", "Beacon"].map((name) => (
                <GridItem key={name} span={12} spanMd={6}>
                  <Card>
                    <CardHeader>
                      <CardTitle>{name}</CardTitle>
                      <CardDescription>Updated today</CardDescription>
                    </CardHeader>
                    <CardContent><Badge variant="secondary">Active</Badge></CardContent>
                  </Card>
                </GridItem>
              ))}
            </Grid>
          </Section>
        </Page>
      </SidebarInset>
    </SidebarProvider>
  )
}
```

## Keyboard shortcut and persistence

Both off by default. `enableKeyboardShortcut` toggles the sidebar with ⌘B / Ctrl+B; `persist` remembers open or collapsed in a cookie across reloads (pass a string to name the cookie). SidebarSearch closes once a result is picked.

```tsx
import { HouseIcon } from "@phosphor-icons/react/ssr"
import { Kbd, Sidebar, SidebarContent, SidebarHeader, SidebarInset, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarProvider } from "@coditas-ai/sunset-ui"

export default function SidebarBehaviour() {
  return (
    <SidebarProvider persist enableKeyboardShortcut>
      <Sidebar collapsible="icon">
        <SidebarHeader />
        <SidebarContent>
          <SidebarMenu>
            <SidebarMenuItem>
              <SidebarMenuButton tooltip="Home"><HouseIcon weight="duotone" /> Home</SidebarMenuButton>
            </SidebarMenuItem>
          </SidebarMenu>
        </SidebarContent>
      </Sidebar>
      <SidebarInset>
        <div style={{ padding: "var(--sunset-space-3)" }}>
          <p>
            Press <Kbd>⌘B</Kbd> (<Kbd>Ctrl B</Kbd>) to toggle it. Reload the page: it remembers.
          </p>
        </div>
      </SidebarInset>
    </SidebarProvider>
  )
}
```

## Rail header

SidebarHeader starts with the sidebar's collapse toggle; put `SidebarBrand` (the app name, with the theme toggle at the right) in it. On the icon rail the header stays and shows only the toggle, centred.

```tsx
import { HouseIcon } from "@phosphor-icons/react/ssr"
import { Sidebar, SidebarBrand, SidebarContent, SidebarGroup, SidebarHeader, SidebarInset, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarProvider } from "@coditas-ai/sunset-ui"

export default function SidebarRailHeader() {
  return (
    <SidebarProvider defaultOpen={false}>
      <Sidebar collapsible="icon">
        <SidebarHeader>
          <SidebarBrand name="Sunset" />
        </SidebarHeader>
        <SidebarContent>
          <SidebarGroup>
            <SidebarMenu>
              <SidebarMenuItem>
                <SidebarMenuButton href="#overview" isActive tooltip="Overview"><HouseIcon weight="duotone" /><span>Overview</span></SidebarMenuButton>
              </SidebarMenuItem>
            </SidebarMenu>
          </SidebarGroup>
        </SidebarContent>
      </Sidebar>
      <SidebarInset>
        <div style={{ padding: "var(--sunset-space-4)", fontSize: "0.875rem" }}>The header stays on the rail and shows only its toggle.</div>
      </SidebarInset>
    </SidebarProvider>
  )
}
```

## Navigation pattern

The full sidebar: `SidebarBrand` in the header, the groups inside `SidebarNav` (a `<nav>` landmark), duotone icons, count pills, and `SidebarUser` as the last item of the list. Collapse it: each section becomes a grey capsule, the current page a solid circle, and one circle glides under the pointer.

```tsx
import { BuildingsIcon, CheckSquareIcon, GearIcon, SquaresFourIcon, UsersIcon } from "@phosphor-icons/react/ssr"
import { DropdownMenuItem, DropdownMenuSeparator, Sidebar, SidebarBrand, SidebarContent, SidebarGroup, SidebarGroupContent, SidebarGroupLabel, SidebarHeader, SidebarInset, SidebarMenu, SidebarMenuBadge, SidebarMenuButton, SidebarMenuItem, SidebarNav, SidebarProvider, SidebarUser } from "@coditas-ai/sunset-ui"

type Item = { name: string; Icon: typeof SquaresFourIcon; active?: boolean; count?: number }
const sections: { label: string; items: Item[] }[] = [
  { label: "Work", items: [{ name: "Dashboard", Icon: SquaresFourIcon, active: true }, { name: "My tasks", Icon: CheckSquareIcon, count: 4 }] },
  { label: "Relationships", items: [{ name: "Contacts", Icon: UsersIcon }, { name: "Accounts", Icon: BuildingsIcon }] },
  { label: "Administration", items: [{ name: "Settings", Icon: GearIcon }] },
]

export default function SidebarNavPreview() {
  return (
    <SidebarProvider>
      <Sidebar collapsible="icon">
        <SidebarContent>
          <SidebarHeader>
            <SidebarBrand name="Sunset" />
          </SidebarHeader>
          <SidebarNav>
            {sections.map((section) => (
              <SidebarGroup key={section.label}>
                <SidebarGroupLabel>{section.label}</SidebarGroupLabel>
                <SidebarGroupContent>
                  <SidebarMenu>
                    {section.items.map(({ name, Icon, active, count }) => (
                      <SidebarMenuItem key={name}>
                        <SidebarMenuButton href={`#${name}`} isActive={active} tooltip={name}>
                          <Icon weight="duotone" />
                          <span>{name}</span>
                        </SidebarMenuButton>
                        {count !== undefined && <SidebarMenuBadge>{count}</SidebarMenuBadge>}
                      </SidebarMenuItem>
                    ))}
                  </SidebarMenu>
                </SidebarGroupContent>
              </SidebarGroup>
            ))}
          </SidebarNav>
          <SidebarGroup>
            <SidebarUser name="Asha Rao" subtitle="Administrator">
              <DropdownMenuItem>My settings</DropdownMenuItem>
              <DropdownMenuSeparator />
              <DropdownMenuItem>Sign out</DropdownMenuItem>
            </SidebarUser>
          </SidebarGroup>
        </SidebarContent>
      </Sidebar>
      <SidebarInset>
        <div style={{ padding: "var(--sunset-space-4)", fontSize: "0.875rem" }}>Collapse the sidebar with the toggle in its header.</div>
      </SidebarInset>
    </SidebarProvider>
  )
}
```

#### SidebarBrand

The app name for the `SidebarHeader`, with the theme toggle at the right. The name (and its `description` line) hides on the icon rail.

| Prop | Type | Default | Description |
|---|---|---|---|
| `collapsedLogo?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `logo` | What the collapsed icon rail shows instead of the name: a small mark. |
| `description?` | `string` | `none` | A muted second line under the name, such as the product area ("studio"). Hides with the name on the icon rail. |
| `href?` | `string` | `none` | Makes the logo and name a link, usually to the app's home page. |
| `logo?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | The app's logo (an `<img>`, an `<svg>` or an icon) before the name, 24px tall. |
| `name` | `string` | — | The app's name. |
| `themeToggle?` | `boolean` | `true` | Show the light/dark toggle. Turn it off for an app that is light only. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### SidebarNav

Wraps the navigation groups in a `<nav>` landmark. Put the account card outside it.

| Prop | Type | Default | Description |
|---|---|---|---|
| `label?` | `string` | `"Sections"` | The landmark's name, read by screen readers. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Parent pages

A row with child pages under it: put the SidebarMenuItem in a Collapsible, the SidebarMenuButton (with `expandable`, for a chevron that turns as it opens) in a CollapsibleTrigger, and a SidebarMenuSub in the CollapsibleContent. Collapsed to icons, the child pages open in a flyout. `persist` takes a cookie name too, for two apps on one domain.

```tsx
import { FolderIcon, HouseIcon } from "@phosphor-icons/react/ssr"
import {
  Collapsible,
  CollapsibleContent,
  CollapsibleTrigger,
  Sidebar,
  SidebarBrand,
  SidebarContent,
  SidebarGroup,
  SidebarGroupContent,
  SidebarHeader,
  SidebarInset,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarMenuSub,
  SidebarMenuSubButton,
  SidebarMenuSubItem,
  SidebarNav,
  SidebarProvider,
} from "@coditas-ai/sunset-ui"

export default function SidebarPages() {
  return (
    <SidebarProvider persist="docs_preview_sidebar">
      <Sidebar collapsible="icon">
        <SidebarContent>
          <SidebarHeader>
            <SidebarBrand name="Sunset" />
          </SidebarHeader>
          <SidebarNav>
            <SidebarGroup>
              <SidebarGroupContent>
                <SidebarMenu>
                  <SidebarMenuItem>
                    <SidebarMenuButton href="#home" tooltip="Home"><HouseIcon weight="duotone" /><span>Home</span></SidebarMenuButton>
                  </SidebarMenuItem>
                  <Collapsible defaultOpen>
                    <SidebarMenuItem>
                      <CollapsibleTrigger>
                        <SidebarMenuButton expandable tooltip="Projects"><FolderIcon weight="duotone" /><span>Projects</span></SidebarMenuButton>
                      </CollapsibleTrigger>
                      <CollapsibleContent>
                        <SidebarMenuSub>
                          <SidebarMenuSubItem><SidebarMenuSubButton href="#atlas" isActive>Atlas</SidebarMenuSubButton></SidebarMenuSubItem>
                          <SidebarMenuSubItem><SidebarMenuSubButton href="#beacon">Beacon</SidebarMenuSubButton></SidebarMenuSubItem>
                        </SidebarMenuSub>
                      </CollapsibleContent>
                    </SidebarMenuItem>
                  </Collapsible>
                </SidebarMenu>
              </SidebarGroupContent>
            </SidebarGroup>
          </SidebarNav>
        </SidebarContent>
      </Sidebar>
      <SidebarInset />
    </SidebarProvider>
  )
}
```

## Account card

`SidebarUser` in a SidebarFooter: the person's badge, name and a line under it. Its children are the DropdownMenu items; a click anywhere on the card opens them upward. On the icon rail only the badge shows and the name is its tooltip.

```tsx
import { HouseIcon } from "@phosphor-icons/react/ssr"
import { DropdownMenuItem, DropdownMenuSeparator, Sidebar, SidebarContent, SidebarFooter, SidebarGroup, SidebarInset, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarProvider, SidebarUser, Stack } from "@coditas-ai/sunset-ui"

function Shell({ open, note }: { open: boolean; note: string }) {
  return (
    <div style={{ width: "25rem", height: "100svh", border: "1px solid var(--sunset-border)", borderRadius: "0.75rem", overflow: "hidden", display: "flex", transform: "translateZ(0)" }}>
      <SidebarProvider defaultOpen={open}>
        <Sidebar collapsible="icon">
          <SidebarContent>
            <SidebarGroup>
              <SidebarMenu>
                <SidebarMenuItem>
                  <SidebarMenuButton href="#overview" isActive tooltip="Overview"><HouseIcon weight="duotone" /><span>Overview</span></SidebarMenuButton>
                </SidebarMenuItem>
              </SidebarMenu>
            </SidebarGroup>
          </SidebarContent>
          <SidebarFooter>
            <SidebarUser name="Asha Rao" subtitle="Account executive" online>
              <DropdownMenuItem>Profile</DropdownMenuItem>
              <DropdownMenuItem>Settings</DropdownMenuItem>
              <DropdownMenuSeparator />
              <DropdownMenuItem>Sign out</DropdownMenuItem>
            </SidebarUser>
          </SidebarFooter>
        </Sidebar>
        <SidebarInset>
          <div style={{ padding: "var(--sunset-space-4)", fontSize: "0.875rem" }}>{note}</div>
        </SidebarInset>
      </SidebarProvider>
    </div>
  )
}

export default function SidebarUserPreview() {
  return (
    <Stack direction="row" wrap gap={4}>
      <Shell open note="Click the card: the menu opens upward." />
      <Shell open={false} note="On the rail only the badge shows; the name is its tooltip." />
    </Stack>
  )
}
```

#### SidebarUser

The signed-in person's account card for the `SidebarFooter`: their badge, name and a line under it, and a menu that opens upward. On the icon rail only the badge shows, and the name becomes its tooltip.

| Prop | Type | Default | Description |
|---|---|---|---|
| `children` | `ReactNode` | — | The menu's items: `DropdownMenuItem`s, groups and separators. |
| `name` | `string` | — | The person's name. The card's accessible name is `Account: <name>`. |
| `online?` | `boolean` | `true` | Shows the green ring on the badge. |
| `src?` | `string` | — | The picture's URL. Without it, the initials show. |
| `subtitle?` | `string` | — | A muted line under the name, such as their role or email. |
| … | | | Plus 286 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Logo and home link

`logo` on SidebarBrand puts the app's logo (24px tall) before the name; `collapsedLogo` is the mark the icon rail keeps (it defaults to none, so the rail shows only its toggle); `href` makes logo and name a link home; `themeToggle={false}` hides the light/dark toggle for a light-only app.

```tsx
import { HouseIcon } from "@phosphor-icons/react/ssr"
import { Sidebar, SidebarBrand, SidebarContent, SidebarGroup, SidebarHeader, SidebarInset, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarProvider } from "@coditas-ai/sunset-ui"

function Logo() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <rect width="24" height="24" rx="6" fill="#4A93FF" />
      <path d="M7 12h10M12 7v10" stroke="#FFFFFF" strokeWidth="2.5" strokeLinecap="round" />
    </svg>
  )
}

export default function SidebarBrandLogo() {
  return (
    <SidebarProvider>
      <Sidebar collapsible="icon">
        <SidebarHeader>
          <SidebarBrand name="Vendr" logo={<Logo />} collapsedLogo={<Logo />} href="#dashboard" themeToggle={false} />
        </SidebarHeader>
        <SidebarContent>
          <SidebarGroup>
            <SidebarMenu>
              <SidebarMenuItem>
                <SidebarMenuButton href="#overview" isActive tooltip="Overview"><HouseIcon weight="duotone" /><span>Overview</span></SidebarMenuButton>
              </SidebarMenuItem>
            </SidebarMenu>
          </SidebarGroup>
        </SidebarContent>
      </Sidebar>
      <SidebarInset>
        <div style={{ padding: "var(--sunset-space-4)", fontSize: "0.875rem" }}>Collapse the sidebar: the rail keeps the mark.</div>
      </SidebarInset>
    </SidebarProvider>
  )
}
```

## A second line under the name

`description` on SidebarBrand adds a muted line under the name, such as the product area ("studio"). On the icon rail it hides with the name and the rail keeps `collapsedLogo`.

```tsx
import { HouseIcon } from "@phosphor-icons/react/ssr"
import { Sidebar, SidebarBrand, SidebarContent, SidebarGroup, SidebarHeader, SidebarInset, SidebarMenu, SidebarMenuButton, SidebarMenuItem, SidebarProvider } from "@coditas-ai/sunset-ui"

function Logo() {
  return (
    <svg viewBox="0 0 24 24" aria-hidden="true">
      <rect width="24" height="24" rx="6" fill="#4A93FF" />
      <path d="M7 12h10M12 7v10" stroke="#FFFFFF" strokeWidth="2.5" strokeLinecap="round" />
    </svg>
  )
}

export default function SidebarBrandDescription() {
  return (
    <SidebarProvider>
      <Sidebar collapsible="icon">
        <SidebarHeader>
          <SidebarBrand name="Acme" description="studio" logo={<Logo />} collapsedLogo={<Logo />} href="#home" themeToggle={false} />
        </SidebarHeader>
        <SidebarContent>
          <SidebarGroup>
            <SidebarMenu>
              <SidebarMenuItem>
                <SidebarMenuButton href="#overview" isActive tooltip="Overview"><HouseIcon weight="duotone" /><span>Overview</span></SidebarMenuButton>
              </SidebarMenuItem>
            </SidebarMenu>
          </SidebarGroup>
        </SidebarContent>
      </Sidebar>
      <SidebarInset>
        <div style={{ padding: "var(--sunset-space-4)", fontSize: "0.875rem" }}>The second line is muted; collapse the sidebar and both lines hide, the rail keeps the mark.</div>
      </SidebarInset>
    </SidebarProvider>
  )
}
```
