---
name: templates/assistant-panel.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/templates/assistant-panel.md.

# AssistantPanel

A chat card docked beside the page: ask in plain text, get an answer with its steps and the records it came from.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { AssistantPanel, AssistantAnswer, AssistantCitation, AssistantOptions, AssistantPanelProps } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** `complementary` (`aside`) named by its title; the conversation is a `log`, so a new answer is announced; Suggestions is a `menu`.
- **Keyboard:** Tab moves through the panel; in Suggestions ArrowDown/ArrowUp move (wrapping); Escape closes the panel, or only the topmost layer when a dialog or menu is open, and focus returns to what opened it.

## Default

Put it after your page content inside a flex row: opening it grows a 320px card beside the page, which narrows to make room. You hold `open` and give `onAsk` a function that returns an `AssistantAnswer` (`answer`, and optionally `steps`, `citations` and an `id`). It keeps the conversation and the draft while closed. This example answers after about two seconds, and its last suggestion fails to show the error line.

```tsx
"use client"

import * as React from "react"
import { AssistantPanel, Button, type AssistantAnswer } from "@coditas-ai/sunset-ui"

// Sample questions, answers and copy (from ORIO): replace them with your own.
const SUGGESTIONS = [
  "What is moving in the pipeline?",
  "Which deals are at risk this quarter?",
  "Which risks need me today?",
  "What did we promise customers this week?",
  "Generate a report from last 7 day's data",
]

// A sample stand-in for your API: it takes about two seconds, and the last suggestion fails, to show the error line.
const onAsk = (question: string, { signal }: { signal: AbortSignal }) =>
  new Promise<AssistantAnswer>((resolve, reject) => {
    const timer = setTimeout(() => {
      if (question === SUGGESTIONS[4]) return reject(new Error("The mock API failed on purpose"))
      resolve({
        id: question,
        answer: "Three deals are at risk this quarter.\nThe largest is Acme's renewal: no activity in 21 days.",
        steps: ["Read the 9 open deals in the pipeline.", "Kept the ones with no activity in 14 days.", "Sorted them by value."],
        citations: [
          { id: "1", type: "opp", label: "Acme renewal", snippet: "Closing in May, no activity in 21 days" },
          { id: "2", type: "contact", label: "Dana Lee", snippet: "Last contacted 3 weeks ago" },
        ],
      })
    }, 2000)
    signal.addEventListener("abort", () => {
      clearTimeout(timer)
      reject(new DOMException("Aborted", "AbortError"))
    })
  })

// The panel is a flex item beside the page, so the page narrows when it opens. The frame is a size container,
// so the panel takes the frame's height (on a real page it takes the window's).
export default function AssistantPanelDefault() {
  const [open, setOpen] = React.useState(false)
  return (
    <>
      <div style={{ flex: 1, minWidth: 0, margin: "var(--sunset-space-2)", padding: "var(--sunset-space-6)", borderRadius: "0.75rem", background: "var(--sunset-background)" }}>
        <Button variant="secondary" size="small" aria-pressed={open} onClick={() => setOpen((o) => !o)}>
          Assistant
        </Button>
        <p>The page narrows to make room. Ask something, or pick a suggestion.</p>
      </div>
      <AssistantPanel
        open={open}
        onOpenChange={setOpen}
        onAsk={onAsk}
        suggestions={SUGGESTIONS}
        emptyTitle="Ask about anything in ORIO"
        emptyDescription="Read-only, and limited to what your role can see. Every answer links the records it came from."
        placeholder="Ask about any record…"
      />
    </>
  )
}
```

#### AssistantPanel

A chat card docked at the right of the page, beside the content. Opening it adds the card and the page shrinks to make room, instead of being covered. It keeps the whole conversation, and the unsent draft, while closed.

| Prop | Type | Default | Description |
|---|---|---|---|
| `defaultOpen?` | `boolean` | `false` | Whether it starts open, when `open` isn't controlled. |
| `emptyDescription?` | `string` | `none` | A line of help under the title when the conversation is empty. |
| `emptyTitle?` | `string` | `"Ask anything"` | The title under the orb when the conversation is empty. |
| `errorText?` | `string` | `"That did not come back. Ask again, or narrow the question."` | The assistant's turn when `onAsk` fails. |
| `onAsk` | `(question: string, context: { signal: AbortSignal; }) => Promise<AssistantAnswer>` | — | Gets the answer to a question. `signal` is aborted when the panel unmounts. A rejection, or an `answer` that is not a string, shows `errorText`. |
| `onOpenChange?` | `(open: boolean) => void` | — | Called with the new state when the panel's close button or Escape closes it. |
| `onRate?` | `(answerId: string \| undefined, rating: "down" \| "up" \| null) => void` | — | Called with the answer's `id` and `"up"`, `"down"` or `null` (cleared). Without it the rating is only shown on screen. |
| `open?` | `boolean` | — | Whether the panel is open. Pair with `onOpenChange`. |
| `placeholder?` | `string` | `"Ask anything…"` | The input's placeholder, also its accessible name. |
| `renderCitation?` | `(citation: AssistantCitation) => ReactNode` | — | How to draw a citation, for example with your router's link. Default: an `<a>` with the snippet as its title. |
| `suggestions?` | `string[]` | `none` | Questions offered as pills until the first one is picked, then as a "Suggestions" tab on the input. |
| `thinkingLines?` | `string[]` | — | The lines the thinking line steps through while an answer is on its way. Default: ThinkingLine's four lines. |
| … | | | Plus 277 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### AssistantAnswer

What `onAsk` returns.

| Prop | Type | Default | Description |
|---|---|---|---|
| `answer` | `string` | — | Plain text. `"\n"` starts a new paragraph. |
| `citations?` | `AssistantCitation[]` | — | The records the answer was read from, listed under it. |
| `steps?` | `string[]` | — | What was done to get the answer, in order. Empty or missing hides the steps card. |
| `id?` | `string` | — | Passed back to `onRate`. |

#### AssistantCitation

A record an answer was read from, shown as a link under the answer.

| Prop | Type | Default | Description |
|---|---|---|---|
| `id` | `string` | — | — |
| `type` | `string` | — | What kind of record it is. Apps use it to pick the route for the link. |
| `label` | `string` | — | — |
| `snippet?` | `string` | — | Shown as the link's tooltip. |

#### AssistantOptions

What an `AssistantPanel` needs besides `open`. `SidebarProvider`'s `assistant` prop takes the same.

| Prop | Type | Default | Description |
|---|---|---|---|
| `onAsk` | `(question: string, context: { signal: AbortSignal; }) => Promise<AssistantAnswer>` | — | Gets the answer to a question. `signal` is aborted when the panel unmounts. A rejection, or an `answer` that is not a string, shows `errorText`. |
| `suggestions?` | `string[]` | `none` | Questions offered as pills until the first one is picked, then as a "Suggestions" tab on the input. |
| `emptyTitle?` | `string` | `"Ask anything"` | The title under the orb when the conversation is empty. |
| `emptyDescription?` | `string` | `none` | A line of help under the title when the conversation is empty. |
| `placeholder?` | `string` | `"Ask anything…"` | The input's placeholder, also its accessible name. |
| `title?` | `string` | `"Assistant"` | The heading, and the card's accessible name. |
| `thinkingLines?` | `string[]` | — | The lines the thinking line steps through while an answer is on its way. Default: ThinkingLine's four lines. |
| `errorText?` | `string` | `"That did not come back. Ask again, or narrow the question."` | The assistant's turn when `onAsk` fails. |
| `renderCitation?` | `(citation: AssistantCitation) => ReactNode` | — | How to draw a citation, for example with your router's link. Default: an `<a>` with the snippet as its title. |
| `onRate?` | `(answerId: string \| undefined, rating: "down" \| "up" \| null) => void` | — | Called with the answer's `id` and `"up"`, `"down"` or `null` (cleared). Without it the rating is only shown on screen. |

#### AssistantPanelProps

```ts
Sealed<Omit<DetailedHTMLProps<HTMLAttributes<HTMLDivElement>, HTMLDivElement>, "children">> & AssistantOptions & { open?: boolean | undefined; defaultOpen?: boolean | undefined; onOpenChange?: ((open: boolean) => void) | undefined; }
```

## In the app shell

The usual way: `assistant={{ onAsk, … }}` on `SidebarProvider` adds an "Assistant" button to the `TopBar` and docks the card after `SidebarInset`, with no other setup. Without `onAsk`, or with `assistant={false}`, there is no button and no card, and nothing else changes. It is not shown below 768px. With a `collapsible="icon"` sidebar and the window at 1440px or narrower, opening the card folds the sidebar to its rail (the fold is never saved) and closing it unfolds it; expanding the sidebar closes the card. Above 1440px neither affects the other. The window decides, not this frame: try it at 1440px and at 1920px.

```tsx
"use client"

import { FolderIcon, GearIcon, HouseIcon } from "@phosphor-icons/react/ssr"
import {
  Breadcrumb,
  BreadcrumbItem,
  BreadcrumbList,
  BreadcrumbPage,
  Card,
  CardContent,
  CardDescription,
  CardHeader,
  CardTitle,
  Sidebar,
  SidebarBrand,
  SidebarContent,
  SidebarGroup,
  SidebarHeader,
  SidebarInset,
  SidebarMenu,
  SidebarMenuButton,
  SidebarMenuItem,
  SidebarProvider,
  TopBar,
  type AssistantAnswer,
} from "@coditas-ai/sunset-ui"

// Sample questions, answers and copy (from ORIO): replace them with your own.
const SUGGESTIONS = [
  "What is moving in the pipeline?",
  "Which deals are at risk this quarter?",
  "Which risks need me today?",
  "What did we promise customers this week?",
  "Generate a report from last 7 day's data",
]

// A sample stand-in for your API: about two seconds, and the last suggestion fails, to show the error line.
const onAsk = (question: string, { signal }: { signal: AbortSignal }) =>
  new Promise<AssistantAnswer>((resolve, reject) => {
    const timer = setTimeout(() => {
      if (question === SUGGESTIONS[4]) return reject(new Error("The mock API failed on purpose"))
      resolve({
        id: question,
        answer: "Three deals are at risk this quarter.\nThe largest is Acme's renewal: no activity in 21 days.",
        steps: ["Read the 9 open deals in the pipeline.", "Kept the ones with no activity in 14 days.", "Sorted them by value."],
        citations: [
          { id: "1", type: "opp", label: "Acme renewal", snippet: "Closing in May, no activity in 21 days" },
          { id: "2", type: "contact", label: "Dana Lee", snippet: "Last contacted 3 weeks ago" },
        ],
      })
    }, 2000)
    signal.addEventListener("abort", () => {
      clearTimeout(timer)
      reject(new DOMException("Aborted", "AbortError"))
    })
  })

// `assistant` on SidebarProvider adds the "Assistant" button to the TopBar and docks the card after SidebarInset.
// With the window at 1440px or narrower, opening it folds the sidebar to its rail and closing unfolds it.
// The frame is a size container, so the card takes the frame's height (on a real page, the window's).
export default function AssistantPanelShell() {
  return (
    <SidebarProvider
      assistant={{
        onAsk,
        suggestions: SUGGESTIONS,
        emptyTitle: "Ask about anything in ORIO",
        emptyDescription: "Read-only, and limited to what your role can see. Every answer links the records it came from.",
        placeholder: "Ask about any record…",
      }}
    >
      <Sidebar variant="inset" collapsible="icon">
        <SidebarHeader>
          <SidebarBrand name="ORIO" />
        </SidebarHeader>
        <SidebarContent>
          <SidebarGroup>
            <SidebarMenu>
              <SidebarMenuItem>
                <SidebarMenuButton href="#overview" isActive tooltip="Overview"><HouseIcon weight="duotone" /><span>Overview</span></SidebarMenuButton>
              </SidebarMenuItem>
              <SidebarMenuItem>
                <SidebarMenuButton href="#deals" tooltip="Deals"><FolderIcon weight="duotone" /><span>Deals</span></SidebarMenuButton>
              </SidebarMenuItem>
              <SidebarMenuItem>
                <SidebarMenuButton href="#settings" tooltip="Settings"><GearIcon weight="duotone" /><span>Settings</span></SidebarMenuButton>
              </SidebarMenuItem>
            </SidebarMenu>
          </SidebarGroup>
        </SidebarContent>
      </Sidebar>
      <SidebarInset>
        <TopBar
          breadcrumb={
            <Breadcrumb>
              <BreadcrumbList>
                <BreadcrumbItem><BreadcrumbPage>Overview</BreadcrumbPage></BreadcrumbItem>
              </BreadcrumbList>
            </Breadcrumb>
          }
        />
        <div style={{ padding: "var(--sunset-space-6)" }}>
          <Card>
            <CardHeader>
              <CardTitle>Pipeline</CardTitle>
              <CardDescription>Open the assistant: the page narrows to make room.</CardDescription>
            </CardHeader>
            <CardContent>Nine open deals.</CardContent>
          </Card>
        </div>
      </SidebarInset>
    </SidebarProvider>
  )
}
```
