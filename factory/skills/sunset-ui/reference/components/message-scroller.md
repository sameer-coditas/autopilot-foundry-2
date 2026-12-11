---
name: components/message-scroller.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/message-scroller.md.

# MessageScroller

The scrolling list of a conversation that follows new messages.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { MessageScroller, MessageScrollerButton, MessageScrollerContent, MessageScrollerItem, MessageScrollerProvider, MessageScrollerViewport, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A `log`: a message added at the end is announced. Its jump-to-latest button is named.
- **Keyboard:** Tab reaches the jump button; Enter scrolls to the latest message.

## Default

Stays at the bottom as messages arrive; a button returns there after scrolling up.

```tsx
import { Bubble, BubbleContent, Message, MessageContent, MessageScroller, MessageScrollerButton, MessageScrollerContent, MessageScrollerItem, MessageScrollerProvider, MessageScrollerViewport } from "@coditas-ai/sunset-ui"

const messages = Array.from({ length: 12 }, (_, i) => ({ id: i, mine: i % 2 === 1, text: `Message ${i + 1}` }))

export default function MessageScrollerDefault() {
  return (
    <MessageScrollerProvider>
      <MessageScroller>
        <MessageScrollerViewport>
          <MessageScrollerContent>
            {messages.map((m) => (
              <MessageScrollerItem key={m.id}>
                <Message align={m.mine ? "end" : "start"}>
                  <MessageContent>
                    {m.mine ? <Bubble><BubbleContent>{m.text}</BubbleContent></Bubble> : <div>{m.text}</div>}
                  </MessageContent>
                </Message>
              </MessageScrollerItem>
            ))}
          </MessageScrollerContent>
        </MessageScrollerViewport>
        <MessageScrollerButton />
      </MessageScroller>
    </MessageScrollerProvider>
  )
}
```

#### MessageScroller

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MessageScrollerButton

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"small"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"secondary"` | Visual style, as for Button's `variant`. |
| `behavior?` | `ScrollBehavior` | — | — |
| `direction?` | `MessageScrollerButtonDirection` | — | — |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MessageScrollerContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MessageScrollerItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `messageId?` | `string` | — | — |
| `scrollAnchor?` | `boolean` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MessageScrollerProvider

| Prop | Type | Default | Description |
|---|---|---|---|
| `autoScroll?` | `boolean` | — | — |
| `children?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | — |
| `defaultScrollPosition?` | `MessageScrollerDefaultScrollPosition` | — | — |
| `scrollEdgeThreshold?` | `number` | — | — |
| `scrollMargin?` | `number` | — | — |
| `scrollPreviousItemPeek?` | `number` | — | — |

#### MessageScrollerViewport

| Prop | Type | Default | Description |
|---|---|---|---|
| `preserveScrollOnPrepend?` | `boolean` | — | — |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### useMessageScroller

```ts
() => { scrollToEnd: (options?: MessageScrollerScrollOptions | undefined) => boolean; scrollToMessage: (messageId: string, options?: MessageScrollerScrollOptions | undefined) => boolean; scrollToStart: (options?: MessageScrollerScrollOptions | undefined) => boolean; }
```

#### useMessageScrollerScrollable

```ts
() => MessageScrollerScrollable
```

#### useMessageScrollerVisibility

```ts
() => MessageScrollerVisibilityState
```
