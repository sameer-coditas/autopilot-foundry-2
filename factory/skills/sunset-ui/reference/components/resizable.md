---
name: components/resizable.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/resizable.md.

# Resizable

Panels the user resizes by dragging the handle between them.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { ResizableHandle, ResizablePanel, ResizablePanelGroup } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `separator` handles with `aria-valuenow`.
- **Keyboard:** Tab reaches each handle; arrows resize; Home/End go to the limits.

## Default

Horizontal or vertical, nested as needed.

```tsx
import { ResizableHandle, ResizablePanel, ResizablePanelGroup } from "@coditas-ai/sunset-ui"

const pane = { height: "100%", display: "grid", placeItems: "center" }

export default function ResizableDefault() {
  return (
    <ResizablePanelGroup orientation="horizontal">
      <ResizablePanel defaultSize="40%">
        <div style={pane}>One</div>
      </ResizablePanel>
      <ResizableHandle withHandle />
      <ResizablePanel>
        <ResizablePanelGroup orientation="vertical">
          <ResizablePanel>
            <div style={pane}>Two</div>
          </ResizablePanel>
          <ResizableHandle />
          <ResizablePanel>
            <div style={pane}>Three</div>
          </ResizablePanel>
        </ResizablePanelGroup>
      </ResizablePanel>
    </ResizablePanelGroup>
  )
}
```

#### ResizableHandle

| Prop | Type | Default | Description |
|---|---|---|---|
| `withHandle?` | `boolean` | `false` | Show a small grip (4×24px) on the divider so it reads as draggable. The whole divider is draggable either way. |
| `disabled?` | `boolean` | — | When disabled, the separator cannot be used to resize its neighboring panels. |
| `disableDoubleClick?` | `boolean` | — | When true, double-clicking this `Separator` will not reset its `Panel` to its default size. |
| `elementRef?` | `((instance: HTMLDivElement \| null) => void \| (() => VoidOrUndefinedOnly)) \| RefObject<HTMLDivElement \| null>` | — | Ref attached to the root `HTMLDivElement`. |
| `preview?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Overrides the `Group` default preview for this `Separator` when `resizePreviewMode` is "separator". |
| … | | | Plus 274 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ResizablePanel

| Prop | Type | Default | Description |
|---|---|---|---|
| `collapsedSize?` | `string \| number` | — | Panel size when collapsed; defaults to 0%. |
| `collapsedThreshold?` | `string \| number` | — | Distance a collapsible panel must be resized past its `minSize` to collapse, or past its `collapsedSize` to expand. Defaults to half the distance between `collapsedSize` and `minSize`. |
| `collapsible?` | `boolean` | — | This panel can be collapsed. |
| `defaultSize?` | `string \| number` | — | Default size of Panel within its parent group; default is auto-assigned based on the total number of Panels. |
| `disabled?` | `boolean` | — | When disabled, a panel cannot be resized either directly or indirectly (by resizing another panel). |
| `elementRef?` | `RefObject<HTMLDivElement \| null> \| ((instance: HTMLDivElement \| null) => void \| (() => VoidOrUndefinedOnly))` | — | Ref attached to the root `HTMLDivElement`. |
| `groupResizeBehavior?` | `"preserve-pixel-size" \| "preserve-relative-size"` | — | How should this Panel behave if the parent Group is resized? Defaults to `preserve-relative-size`. |
| `maxSize?` | `string \| number` | — | Maximum size of Panel within its parent group; defaults to `"100%"`. |
| `minSize?` | `string \| number` | — | Minimum size of Panel within its parent group; defaults to 0%. |
| `onResize?` | `(panelSize: PanelSize, id: string \| number \| undefined, prevPanelSize: PanelSize \| undefined) => void` | — | Called when panel sizes change. |
| `panelRef?` | `((instance: PanelImperativeHandle \| null) => void \| (() => VoidOrUndefinedOnly)) \| RefObject<PanelImperativeHandle \| null>` | — | Exposes the following imperative API: - `collapse(): void` - `expand(): void` - `getSize(): number` - `isCollapsed(): boolean` - `resize(size: number): void` |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### ResizablePanelGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| `defaultLayout?` | `Layout` | — | Default layout for the Group. |
| `disableCursor?` | `boolean` | — | This library sets custom mouse cursor styles to indicate drag state. Use this prop to disable that behavior for Panels and Separators in this group. |
| `disabled?` | `boolean` | — | Disable resize functionality. |
| `elementRef?` | `RefObject<HTMLDivElement \| null> \| ((instance: HTMLDivElement \| null) => void \| (() => VoidOrUndefinedOnly))` | — | Ref attached to the root `HTMLDivElement`. |
| `groupRef?` | `((instance: GroupImperativeHandle \| null) => void \| (() => VoidOrUndefinedOnly)) \| RefObject<GroupImperativeHandle \| null>` | — | Exposes the following imperative API: - `getLayout(): Layout` - `setLayout(layout: Layout): void` |
| `onLayoutChange?` | `(layout: Layout) => void \| undefined` | — | Called when the Group's layout is changing. |
| `onLayoutChanged?` | `(layout: Layout, meta: LayoutChangedMeta) => void` | — | Called after the Group's layout has been changed. |
| `orientation?` | `"horizontal" \| "vertical"` | — | Specifies the resizable orientation ("horizontal" or "vertical"); defaults to "horizontal" |
| `resizePreviewMode?` | `ResizePreviewMode` | — | Controls whether pointer dragging updates `Panel`s sizes immediately, or renders overlay separator previews until the pointer is released. |
| `resizeTargetMinimumSize?` | `{ coarse: number; fine: number; }` | — | Minimum size of the resizable hit target area (either `Separator` or `Panel` edge) This threshold ensures are large enough to avoid mis-clicks. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
