---
name: components/voice-composer.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/voice-composer.md.

# VoiceComposer

A voice turn: the orb, the live transcript, one large mic button and a text fallback.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { VoiceComposer, VoiceState } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).
- <this component /> must be used inside <Composer />

## Accessibility

- **Roles:** A `group` named Voice. The state is announced in a `status` region (Listening, Thinking, Speaking); the transcript is a polite live region. The mic button's name says what it will do (Start speaking, Stop listening, Cancel, Interrupt).
- **Keyboard:** Tab to the mic button and Enter or Space; Escape anywhere in it stops listening or interrupts. "Type instead" opens a text Composer and moves focus to it.
- **Notes:** Always pass `onSubmit`: the text fallback is how users who can't or won't speak take part.

## Default

Four states you set from your audio and model events: `idle`, `listening`, `processing` and `speaking`. The orb shows each (breathing, listening, working, composing); listening pulses a ring around the button and speaking shows a wave. The mic button does what the state calls for: start, stop, cancel or interrupt. Escape stops or interrupts too. Press the microphone to try a pretend turn. The [Voice patterns](/docs/voice) guide covers turn-taking, barge-in, errors and confirmation.

```tsx
"use client"

import * as React from "react"
import { VoiceComposer, type VoiceState } from "@coditas-ai/sunset-ui"

// A pretend voice turn: listening, then thinking, then speaking, then back to idle. A real app sets
// `state` from its microphone, recognition and speech events.
const HEARD = "Book a table for two tonight at eight"
const SAID = "Lumen has a table for two at 8pm. Shall I book it?"

export default function VoiceComposerDefault() {
  const [state, setState] = React.useState<VoiceState>("idle")
  const [transcript, setTranscript] = React.useState("")
  const timers = React.useRef<number[]>([])
  const clear = () => {
    timers.current.forEach(clearTimeout)
    timers.current = []
  }
  React.useEffect(() => clear, [])
  const later = (ms: number, fn: () => void) => timers.current.push(window.setTimeout(fn, ms))

  const answer = () => {
    clear()
    setState("processing")
    later(1200, () => {
      setState("speaking")
      setTranscript(SAID)
      later(3500, () => setState("idle"))
    })
  }

  return (
    <VoiceComposer
      state={state}
      transcript={transcript}
      onStart={() => {
        clear()
        setState("listening")
        setTranscript("")
        HEARD.split(" ").forEach((_, i, words) => later(350 * (i + 1), () => setTranscript(words.slice(0, i + 1).join(" "))))
        later(350 * HEARD.split(" ").length + 700, answer)
      }}
      onStop={answer}
      onInterrupt={() => {
        clear()
        setState("idle")
      }}
      onSubmit={(text) => {
        setTranscript(text)
        answer()
      }}
    />
  )
}
```

#### VoiceComposer

A voice turn: the orb, the live transcript, one large mic button and a text fallback. You own the audio; VoiceComposer shows the `state` you pass and tells you what the user pressed. Escape stops listening or interrupts; the state is announced to screen readers as it changes.

| Prop | Type | Default | Description |
|---|---|---|---|
| `hint?` | `string` | `"Press the microphone and speak."` | Shown in place of the transcript when there is none. |
| `onInterrupt` | `() => void` | — | The mic button or Escape while processing or speaking: stop the answer (barge-in). |
| `onStart` | `() => void` | — | The mic button was pressed while idle: start listening. |
| `onStop` | `() => void` | — | The mic button or Escape while listening: stop listening and send what was heard. |
| `onSubmit?` | `(text: string) => void` | — | The text fallback was sent. Without it there is no "Type instead" button. |
| `state` | `VoiceState` | — | What the voice turn is doing now. You set it from your audio and model events. |
| `transcript?` | `string` | — | The words heard so far (while listening) or being spoken (while speaking). Shown as they arrive and read out politely. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### VoiceState

Where a voice turn is: waiting, hearing the user, working out an answer, or answering aloud.

```ts
"idle" | "listening" | "processing" | "speaking"
```

## In a bottom sheet

On a phone, put it in a `Drawer` from the bottom, under the thumb. A bottom Drawer and a VoiceComposer pad themselves by the safe area, so nothing sits under the home indicator; every button is 44px or more on a touch screen.

```tsx
"use client"

import * as React from "react"
import { Button, Drawer, DrawerContent, DrawerDescription, DrawerHeader, DrawerTitle, DrawerTrigger, VoiceComposer, type VoiceState } from "@coditas-ai/sunset-ui"

// On a phone: the voice composer in a bottom sheet, under the thumb. The sheet pads itself by the safe area.
export default function VoiceComposerSheet() {
  const [state, setState] = React.useState<VoiceState>("idle")
  return (
    <Drawer>
      <DrawerTrigger>
        <Button variant="secondary">Ask by voice</Button>
      </DrawerTrigger>
      <DrawerContent>
        <DrawerHeader>
          <DrawerTitle>Ask by voice</DrawerTitle>
          <DrawerDescription>Speak, or type instead.</DrawerDescription>
        </DrawerHeader>
        <div className="p-4">
          <VoiceComposer
            state={state}
            onStart={() => setState("listening")}
            onStop={() => setState("idle")}
            onInterrupt={() => setState("idle")}
            onSubmit={() => setState("idle")}
          />
        </div>
      </DrawerContent>
    </Drawer>
  )
}
```
