---
name: components/tree.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/tree.md.

# Tree

A hierarchy drawn as a tree with branch lines: each node a label, with an optional figure at the right.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Tree, TreeItem } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A nested list (`ul`/`li`) of labels and values.
- **Keyboard:** None: nothing to operate.

## Default

Nest `TreeItem`s inside `Tree`: each takes a `label` and an optional `value` (a count or an amount, at the right end of its row). Children sit indented under their node, joined by branch lines. Top-level labels are medium weight. Display only: nothing opens or closes, and nothing is added up. Give the `Tree` an `aria-label` when nothing on the page names it.

```tsx
import { Tree, TreeItem } from "@coditas-ai/sunset-ui"

export default function TreeDefault() {
  return (
    <Tree aria-label="Delivery non-billable split">
      <TreeItem label="Non-billable (Delivery)" value="42 FTE">
        <TreeItem label="Buffer" value="30 FTE">
          <TreeItem label="Other than trainees" value="18 FTE" />
          <TreeItem label="Trainees" value="12 FTE" />
        </TreeItem>
        <TreeItem label="Bench" value="12 FTE">
          <TreeItem label="Other than trainees" value="9 FTE" />
          <TreeItem label="Trainees" value="3 FTE" />
        </TreeItem>
      </TreeItem>
    </Tree>
  )
}
```

#### Tree

A hierarchy drawn as a tree: each node is a row with a label and an optional value at the right (a count, an amount), and its children sit indented under it, joined by branch lines. Nest `TreeItem`s to build it.

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### TreeItem

One node of a `Tree`. Put more `TreeItem`s inside it for its children.

| Prop | Type | Default | Description |
|---|---|---|---|
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Child `TreeItem`s, drawn indented under this node with branch lines. |
| `label` | `ReactNode` | — | What the node is ("Buffer", "Trainees"). Top-level nodes show it in medium weight. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
