---
name: components/top-bar.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/top-bar.md.

# TopBar

The frosted bar at the top of the page canvas: breadcrumb and actions.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { TopBar } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- useSidebar must be used within a SidebarProvider.

## Accessibility

- **Roles:** `header` (banner) with its own controls.
- **Keyboard:** Tab moves through its controls in order.

## Default

Put it first inside SidebarInset. `breadcrumb` sits on the left, `actions` on the right; `hideOnScroll` slides it away while the page scrolls down and back on scrolling up.

```tsx
import { Breadcrumb, BreadcrumbItem, BreadcrumbLink, BreadcrumbList, BreadcrumbPage, BreadcrumbSeparator, Button, SidebarInset, SidebarProvider, TopBar } from "@coditas-ai/sunset-ui"

export default function TopBarDefault() {
  return (
    <SidebarProvider>
      <SidebarInset>
        <TopBar
          breadcrumb={
            <Breadcrumb>
              <BreadcrumbList>
                <BreadcrumbItem><BreadcrumbLink href="#docs">Docs</BreadcrumbLink></BreadcrumbItem>
                <BreadcrumbSeparator />
                <BreadcrumbItem><BreadcrumbPage>Overview</BreadcrumbPage></BreadcrumbItem>
              </BreadcrumbList>
            </Breadcrumb>
          }
          actions={<Button variant="secondary" size="small">Share</Button>}
        />
      </SidebarInset>
    </SidebarProvider>
  )
}
```

#### TopBar

The bar at the top of the page canvas (put it first inside `SidebarInset`): a breadcrumb on the left and actions on the right. The sidebar's own header has the collapse toggle; the bar shows one only when the sidebar is collapsed off screen (`collapsible="offcanvas"`). It's a frosted card over the page and sticks to the top as the page scrolls (`sticky={false}` lets it scroll away). When the `SidebarProvider` has the `assistant` prop on, an "Assistant" button after the actions opens and closes the assistant card. It also works without a SidebarProvider, for an app with a top bar and no sidebar: it then sticks to the top of the window.

| Prop | Type | Default | Description |
|---|---|---|---|
| `actions?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Shown on the right. |
| `breadcrumb?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Shown on the left. Usually a `Breadcrumb`. |
| `date?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A muted date or time beside the title ("Monday, 7 December"). |
| `hideOnScroll?` | `boolean` | `false` | Slide the bar away while the page scrolls down, and bring it back on scrolling up. |
| `status?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | `none` | A status before the actions: a Badge, a sync state, an environment name. |
| `sticky?` | `boolean` | `true` | Stick to the top as the page scrolls. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

## Without a sidebar

TopBar works without a SidebarProvider, for an app with a top bar and no sidebar; it then sticks to the window. `title` names the app or page in the heading font, `date` adds a muted date beside it, and `status` sits before the actions. A PageHeader right after the TopBar, or first in the Page after it, joins it in one card.

```tsx
import { Badge, Button, Card, CardContent, Page, PageHeader, Stack, TopBar } from "@coditas-ai/sunset-ui"

export default function TopBarShell() {
  return (
    <Stack gap={3}>
      <TopBar
        sticky={false}
        title="Therix"
        date="Monday, 7 December"
        status={<Badge variant="success">Synced</Badge>}
        actions={<Button size="small">New report</Button>}
      />
      <Page>
        <PageHeader title="Reports" description="A top bar with no sidebar: no SidebarProvider needed. The header right after it joins it in one card." />
        <Card size="sm">
          <CardContent>Page content.</CardContent>
        </Card>
      </Page>
    </Stack>
  )
}
```

## Sticky

`sticky={false}` lets the bar scroll away with the page instead of sticking to the top. The bar has no sidebar toggle of its own: the sidebar's header has it (only a sidebar collapsed off screen with `collapsible="offcanvas"` gets one here).

```tsx
import { Breadcrumb, BreadcrumbItem, BreadcrumbList, BreadcrumbPage, Button, SidebarInset, SidebarProvider, TopBar, Stack } from "@coditas-ai/sunset-ui"

const crumb = (
  <Breadcrumb>
    <BreadcrumbList>
      <BreadcrumbItem><BreadcrumbPage>Overview</BreadcrumbPage></BreadcrumbItem>
    </BreadcrumbList>
  </Breadcrumb>
)

const frame = { width: "40rem", height: "10rem", border: "1px solid var(--sunset-border)", borderRadius: "0.75rem", overflow: "hidden", display: "flex", transform: "translateZ(0)" } as const

export default function TopBarOptions() {
  return (
    <Stack gap={3}>
      <div style={frame}>
        <SidebarProvider>
          <SidebarInset>
            <TopBar sticky={false} breadcrumb={crumb} actions={<Button variant="secondary" size="small">Share</Button>} />
            <div style={{ padding: "var(--sunset-space-4)", fontSize: "0.875rem", height: "25rem" }}>sticky=false: the bar scrolls away with the page instead of sticking to the top. Scroll this page.</div>
          </SidebarInset>
        </SidebarProvider>
      </div>
    </Stack>
  )
}
```
