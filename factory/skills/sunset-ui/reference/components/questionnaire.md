---
name: components/questionnaire.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/questionnaire.md.

# Questionnaire

A step-by-step set of questions with validation and progress.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Questionnaire, QuestionnaireActions, QuestionnaireChoice, QuestionnaireChoiceDescription, QuestionnaireChoices, QuestionnaireDescription, … } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** One question at a time, with a `progressbar`; options are buttons with keyboard shortcuts (`aria-keyshortcuts`); changes are announced (`aria-live`).
- **Keyboard:** Arrows move between options; an option's shortcut key picks it; Enter continues.

## Default

One question at a time, keyboard shortcuts for choices, and a submit at the end.

```tsx
import {
  Questionnaire,
  QuestionnaireActions,
  QuestionnaireChoice,
  QuestionnaireChoiceDescription,
  QuestionnaireChoices,
  QuestionnaireDescription,
  QuestionnaireError,
  QuestionnaireInput,
  QuestionnaireItem,
  QuestionnaireNext,
  QuestionnairePrevious,
  QuestionnaireProgress,
  QuestionnaireSkip,
  QuestionnaireSubmit,
  QuestionnaireTitle,
  toast,
} from "@coditas-ai/sunset-ui"

export default function QuestionnaireDefault() {
  return (
    <Questionnaire
      items={[{ name: "role", required: true }, { name: "feedback" }]}
      onSubmit={(e) => {
        e.preventDefault()
        toast.success("Thanks for your answers")
      }}
    >
      <QuestionnaireProgress />
      <QuestionnaireItem name="role" required>
        <QuestionnaireTitle>What&apos;s your role?</QuestionnaireTitle>
        <QuestionnaireDescription>Pick the closest match.</QuestionnaireDescription>
        <QuestionnaireChoices>
          <QuestionnaireChoice value="engineer">
            Engineer
            <QuestionnaireChoiceDescription>Builds the product</QuestionnaireChoiceDescription>
          </QuestionnaireChoice>
          <QuestionnaireChoice value="designer">Designer</QuestionnaireChoice>
          <QuestionnaireChoice value="product">Product manager</QuestionnaireChoice>
        </QuestionnaireChoices>
        <QuestionnaireError />
      </QuestionnaireItem>
      <QuestionnaireItem name="feedback">
        <QuestionnaireTitle>Anything else?</QuestionnaireTitle>
        <QuestionnaireInput placeholder="Optional" />
      </QuestionnaireItem>
      <QuestionnaireActions>
        <QuestionnairePrevious />
        <QuestionnaireSkip />
        <QuestionnaireNext />
        <QuestionnaireSubmit />
      </QuestionnaireActions>
    </Questionnaire>
  )
}
```

#### Questionnaire

| Prop | Type | Default | Description |
|---|---|---|---|
| `defaultItem?` | `string` | — | — |
| `item?` | `string` | — | — |
| `items?` | `readonly QuestionnaireItemDefinition[]` | — | — |
| `onItemChange?` | `(item: string) => void` | — | — |
| `shortcuts?` | `QuestionnaireShortcutMode` | — | — |
| … | | | Plus 285 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireActions

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireChoice

| Prop | Type | Default | Description |
|---|---|---|---|
| `checked?` | `boolean` | — | — |
| `disabled?` | `boolean` | — | — |
| `onChange?` | `ChangeEventHandler<HTMLInputElement, Element>` | — | — |
| `value` | `string` | — | — |
| … | | | Plus 279 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireChoiceDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireChoices

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireDescription

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireError

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireInput

| Prop | Type | Default | Description |
|---|---|---|---|
| `type?` | `QuestionnaireInputType` | — | — |
| … | | | Plus 305 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireItem

| Prop | Type | Default | Description |
|---|---|---|---|
| `invalid?` | `boolean` | — | — |
| `multiple?` | `boolean` | — | — |
| `name` | `string` | — | — |
| `onStatusChange?` | `(status: QuestionnaireItemStatus) => void` | — | — |
| `required?` | `boolean` | — | — |
| … | | | Plus 280 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireNext

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"default"` | Visual style, as for Button's `variant`. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnairePrevious

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"secondary"` | Visual style, as for Button's `variant`. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireProgress

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireSkip

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"secondary"` | Visual style, as for Button's `variant`. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireSubmit

| Prop | Type | Default | Description |
|---|---|---|---|
| `size?` | `"comfortable" \| "compact" \| "large" \| "medium" \| "small" \| "xsmall"` | `"medium"` | Height: `small` 28px, `medium` 40px, `large` 56px, as for Button. |
| `variant?` | `"default" \| "destructive" \| "ghost" \| "link" \| "link-destructive" \| "link-muted" \| "outline-destructive" \| "primary-outline" \| "secondary"` | `"default"` | Visual style, as for Button's `variant`. |
| … | | | Plus 288 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### QuestionnaireTitle

| Prop | Type | Default | Description |
|---|---|---|---|
| … | | | Plus 278 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |
