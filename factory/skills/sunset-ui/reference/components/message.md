---
name: components/message.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/message.md.

# Message

One message in a conversation, with avatar, header and footer.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Message, MessageAvatar, MessageContent, MessageFooter, MessageGroup, MessageHeader } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** Plain content: author, avatar and text.
- **Keyboard:** Tab reaches any actions inside.

## Default

Messages from the user align to the end.

```tsx
import { Bubble, BubbleContent, Message, MessageAvatar, MessageContent, MessageFooter, MessageGroup, MessageHeader, Avatar, AvatarFallback } from "@coditas-ai/sunset-ui"

export default function MessageDefault() {
  return (
    <MessageGroup>
      <Message>
        <MessageAvatar>
          <Avatar size="sm"><AvatarFallback>AI</AvatarFallback></Avatar>
        </MessageAvatar>
        <MessageContent>
          <MessageHeader>Assistant</MessageHeader>
          <div>How can I help?</div>
          <MessageFooter>10:02</MessageFooter>
        </MessageContent>
      </Message>
      <Message align="end">
        <MessageContent>
          <Bubble><BubbleContent>Summarise this thread.</BubbleContent></Bubble>
        </MessageContent>
      </Message>
    </MessageGroup>
  )
}
```

#### Message

| Prop | Type | Default | Description |
|---|---|---|---|
| `align?` | `"end" \| "start"` | `"start"` | `end` mirrors the message for the current user: avatar on the right, and bubbles, header and footer right-aligned. |
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MessageAvatar

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MessageContent

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MessageFooter

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MessageGroup

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### MessageHeader

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
