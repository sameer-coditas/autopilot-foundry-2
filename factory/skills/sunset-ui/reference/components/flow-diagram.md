---
name: components/flow-diagram.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/flow-diagram.md.

# FlowDiagram

A workflow body drawn as a graph: steps in sequence, parallel fans, branches, loops and try/catch, with each step's run status. Plus a one-line mini for a list row.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { FlowDiagram, FlowDiagramMini, Flow, FlowNode, FlowStatus } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A list of steps; FlowDiagramMini is an `img` named by its `aria-label`.
- **Keyboard:** Clickable steps are buttons: Tab and Enter.
- **Notes:** Give FlowDiagramMini an `aria-label` that says the flow in words.

## Default

`flow` is a list of nodes run top to bottom, each with an `id` and a `kind`. A `step` is a box with a `label`, an optional mono `description`, `meta` at the right (a duration, a line) and `badges`; its `status` (`pending`, `running`, `success`, `failed` or `skipped`) colours the bar at its left, and a failed step gets a red ring, a skipped one fades. `quiet` makes it a small plain code step; `flagged` adds a dashed warning outline. A `terminal` is a start or end pill. A `parallel` fans its `branches` into columns between two rails (`label`, `joinLabel`; `fanOut` for a fan over a run-time list, drawn once and stacked). A `branch` splits into labelled `arms`; when one is `taken`, the others dim. A `loop` boxes its `body` under a `label`, and a `try` draws its `body`, then its `catch` on a dashed connector (`catchLabel`) and its `finally`. Groups nest to any depth. `empty` is shown when `flow` has no nodes. No graph library: it lays itself out and fills its container's width.

```tsx
import { Badge, FlowDiagram } from "@coditas-ai/sunset-ui"

export default function FlowDiagramDefault() {
  return (
    <FlowDiagram
      flow={[
        { kind: "terminal", id: "in", label: "input" },
        { kind: "step", id: "lookup", label: "lookup", description: "customer(input.customerId)", meta: "0.4s", status: "success" },
        {
          kind: "parallel",
          id: "fan",
          joinLabel: "waits for every one",
          branches: [
            [{ kind: "step", id: "pricing", label: "pricing", meta: "1.8s", status: "success" }],
            [{ kind: "step", id: "inventory", label: "inventory", meta: "2.1s", status: "failed", badges: <Badge variant="warning">retried</Badge> }],
          ],
        },
        {
          kind: "branch",
          id: "stock",
          label: "stock.ok",
          arms: [
            { label: "then", flow: [{ kind: "step", id: "quote", label: "quote", status: "skipped" }] },
            { label: "else", flow: [{ kind: "step", id: "waitlist", label: "waitlist", status: "running" }], taken: true },
          ],
        },
        {
          kind: "loop",
          id: "each",
          label: "once per item",
          detail: "input.items",
          body: [{ kind: "step", id: "reserve", label: "reserve", status: "pending" }],
        },
        {
          kind: "try",
          id: "send",
          body: [{ kind: "step", id: "email", label: "email", status: "pending" }],
          catch: [{ kind: "step", id: "log", label: "log.warn(err)", quiet: true }],
          catchLabel: "if it throws · err",
        },
        { kind: "terminal", id: "out", label: "returns", detail: "{ status, price }" },
      ]}
    />
  )
}
```

#### FlowDiagram

A workflow body drawn as a graph, from a nested list of nodes: steps run top to bottom, a `parallel` fans out into columns and joins again, a `branch` splits into labelled arms, a `loop` and a `try` box their bodies. Each step shows its run `status` as a coloured bar. Lays itself out (no graph library); it fills its container's width.

| Prop | Type | Default | Description |
|---|---|---|---|
| `empty?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | Shown instead of the diagram when `flow` is empty. Default: "Nothing to draw." |
| `flow` | `Flow` | — | The body, as a sequence of nodes (see `FlowNode`). |
| `onNodeClick?` | `(id: string) => void` | `none` | Makes every step a button that calls this with its id. |
| `onNodeHover?` | `(id: string \| undefined) => void` | `none` | Called with a step's id when the pointer (or focus) enters it, and with `undefined` when it leaves. |
| `selected?` | `string` | `none` | The id of the step drawn as selected (a 2px primary ring). |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### Flow

A sequence: nodes that run one after another, drawn top to bottom.

```ts
FlowNode[]
```

#### FlowNode

One node of a `FlowDiagram`. A `step` is a box; a `terminal` is a start or end pill; `parallel`, `branch`, `loop` and `try` hold sequences of their own, so the whole body is one nested tree.

```ts
{ kind: "step"; id: string; label: ReactNode; description?: ReactNode; meta?: ReactNode; badges?: ReactNode; status?: FlowStatus | undefined; quiet?: boolean | undefined; flagged?: boolean | undefined; } | { kind: "terminal"; id: string; label: ReactNode; detail?: ReactNode; } | { kind: "parallel"; id: string; label?: ReactNode; joinLabel?: ReactNode; branches: Flow[]; fanOut?: ReactNode; } | { kind: "branch"; id: string; label: ReactNode; joinLabel?: ReactNode; arms: { label: ReactNode; flow: Flow; taken?: boolean | undefined; }[]; } | { kind: "loop"; id: string; label: ReactNode; detail?: ReactNode; badge?: ReactNode; body: Flow; } | { kind: "try"; id: string; body: Flow; catch?: Flow | undefined; catchLabel?: ReactNode; finally?: Flow | undefined; finallyLabel?: ReactNode; }
```

#### FlowStatus

A node's run status: `pending` (not run yet), `running`, `success`, `failed` or `skipped`.

```ts
"failed" | "pending" | "running" | "skipped" | "success"
```

## Hover and click

`onNodeHover` is called with a step's id when the pointer or focus enters it and `undefined` when it leaves; `onNodeClick` makes each step a button; `selected` rings one step in primary. Here hovering a step lights its lines in a `CodeBlock`, and clicking selects it.

```tsx
"use client"

import { useState } from "react"
import { CodeBlock, FlowDiagram, Stack } from "@coditas-ai/sunset-ui"

const SOURCE = `export async function quote(input) {
  const customer = await lookup(input.customerId)
  const [price, stock] = await Promise.all([
    pricing(input.items),
    inventory(input.items),
  ])
  return { customer, price, stock }
}`

// Each step's lines in the file.
const LINES: Record<string, { from: number; to?: number }> = {
  lookup: { from: 2 },
  pricing: { from: 4 },
  inventory: { from: 5 },
}

export default function FlowDiagramSource() {
  const [hovered, setHovered] = useState<string>()
  const [selected, setSelected] = useState<string>()
  return (
    <Stack direction="row" align="start" gap={4}>
      <div style={{ flex: 1, minWidth: 0 }}>
        <FlowDiagram
          selected={selected}
          onNodeHover={setHovered}
          onNodeClick={(id) => setSelected(selected === id ? undefined : id)}
          flow={[
            { kind: "step", id: "lookup", label: "lookup", meta: "L2", status: "success" },
            {
              kind: "parallel",
              id: "fan",
              branches: [
                [{ kind: "step", id: "pricing", label: "pricing", meta: "L4", status: "success" }],
                [{ kind: "step", id: "inventory", label: "inventory", meta: "L5", status: "running" }],
              ],
            },
            { kind: "terminal", id: "out", label: "returns" },
          ]}
        />
      </div>
      <div style={{ width: "22.5rem" }}>
        <CodeBlock lineNumbers highlight={hovered ? LINES[hovered] : undefined}>
          {SOURCE}
        </CodeBlock>
        <p style={{ margin: "var(--sunset-space-2) 0 0", fontSize: "0.75rem", color: "var(--sunset-muted-foreground)" }}>Selected: {selected ?? "none"}</p>
      </div>
    </Stack>
  )
}
```

## Mini

`FlowDiagramMini` takes the same `flow` and draws it on one line for a list row: a dot per step in its status colour (primary without one), stacked dots for a parallel fan, ringed dots for a branch's arms, a circle for a loop. Give it an `aria-label` that says what it shows.

```tsx
import { FlowDiagramMini, Stack } from "@coditas-ai/sunset-ui"

export default function FlowDiagramMiniPreview() {
  return (
    <>
      <Stack direction="row" align="center" justify="between" gap={0}>
        <span>quote</span>
        <FlowDiagramMini
          aria-label="lookup, then pricing and inventory together, then a branch"
          flow={[
            { kind: "step", id: "a", label: "lookup", status: "success" },
            {
              kind: "parallel",
              id: "b",
              branches: [
                [{ kind: "step", id: "c", label: "pricing", status: "success" }],
                [{ kind: "step", id: "d", label: "inventory", status: "failed" }],
              ],
            },
            {
              kind: "branch",
              id: "e",
              label: "stock.ok",
              arms: [
                { label: "then", flow: [{ kind: "step", id: "f", label: "quote" }] },
                { label: "else", flow: [] },
              ],
            },
          ]}
        />
      </Stack>
      <Stack direction="row" align="center" justify="between" gap={0}>
        <span>inbound</span>
        <FlowDiagramMini
          aria-label="classify, then a loop, then a reply"
          flow={[
            { kind: "step", id: "a", label: "classify", status: "running" },
            { kind: "loop", id: "b", label: "once per item", body: [{ kind: "step", id: "c", label: "route" }] },
            { kind: "step", id: "d", label: "reply", status: "pending" },
          ]}
        />
      </Stack>
    </>
  )
}
```

#### FlowDiagramMini

The same body on one line, for a list row: a dot per step in its status colour, stacked dots for a parallel fan, ringed dots for a branch's arms, a circle for a loop. Enough to tell workflows apart at a glance.

| Prop | Type | Default | Description |
|---|---|---|---|
| `flow` | `Flow` | — | The same nodes as `FlowDiagram` takes. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
