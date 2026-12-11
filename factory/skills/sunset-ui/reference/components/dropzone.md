---
name: components/dropzone.md
version: 0.18.0
status: stable
updated: 2026-12-09
---
> @coditas-ai/sunset-ui 0.18.0. Generated, do not edit. The real copy is node_modules/@coditas-ai/sunset-ui/agents/components/dropzone.md.

# Dropzone

An area to drop files on, or browse for them, with the list of chosen files.

> Sunset components can't be restyled: never pass `className`, `style`, `asChild` or `render` (types reject them; they're dropped at runtime).
> For layout, use the layout props or wrap the component in your own element.

```ts
import { Dropzone, DropzoneRejection } from "@coditas-ai/sunset-ui"
```

## Requirements

- Render inside `SunsetProvider` (once, around your app).

## Accessibility

- **Roles:** A file `input`, named by the zone's `aria-label` or `aria-labelledby`; each stored file has a named remove button.
- **Keyboard:** Tab reaches the input; Enter or Space opens the file picker; Tab reaches each remove button.

## Default

`accept` lists the types, `maxSize` is in bytes; refused files are listed under the area and passed to `onReject`. Dropzone does not upload: read the files from `onFilesChange` and send them yourself.

```tsx
import { Dropzone } from "@coditas-ai/sunset-ui"

export default function DropzoneDefault() {
  return (
    <Dropzone accept={["image/*", ".pdf"]} maxSize={5 * 1024 * 1024} />
  )
}
```

#### Dropzone

| Prop | Type | Default | Description |
|---|---|---|---|
| `accept?` | `string[]` | `any file` | Accepted types: file extensions (`".pdf"`), MIME types (`"image/png"`) or families (`"image/*"`). |
| `action?` | `(browse: () => void) => ReactNode` | — | Your own control in place of the "browse" link, such as a secondary Button: it gets `browse`, which opens the file picker (WPB-11, PMS2-G013). The prompt then reads "Drop files here". Default: the "browse" link. |
| `compact?` | `boolean` | `false` | One short row instead of the tall area: the icon, the prompt and the control on a line (LNDOV-G027). |
| `disabled?` | `boolean` | — | — |
| `files?` | `File[]` | — | The chosen files, to control the list. Leave out and Dropzone keeps its own. |
| `fill?` | `boolean` | `false` | The drop area grows to fill its container's height, with its content centred: for a page whose first step is an upload. |
| `hint?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | The line under the prompt. Default: the accepted extensions and the size limit. |
| `invalid?` | `boolean` | `false` | Marks the drop area as failing validation: a red border, and `aria-invalid` on the file input (PMS2-G012, VENDR-G038). |
| `maxSize?` | `number` | — | Largest file in bytes. Larger files are rejected. |
| `multiple?` | `boolean` | `true` | Allow more than one file. |
| `onFilesChange?` | `(files: File[]) => void` | — | Called with the new list when files are added or removed. |
| `onReject?` | `(rejections: DropzoneRejection[]) => void` | — | Called with the files that were refused and why (`type` or `size`). They are also listed under the area. |
| `onRemoveStored?` | `() => void` | — | Called when the remove button of the stored file is pressed. Without it the stored file has no remove button. |
| `preview?` | `boolean` | `false` | A small thumbnail before each chosen image file. |
| `prompt?` | `string \| number \| bigint \| boolean \| ReactElement<unknown, string \| JSXElementConstructor<any>> \| Iterable<ReactNode> \| ReactPortal \| Promise<...>` | — | The text before the browse button. Default: "Drop files here or". |
| `rejectMessage?` | `(rejection: DropzoneRejection) => ReactNode` | — | The text for a refused file. Default: "this type is not accepted" or "larger than 2 MB". |
| `stored?` | `{ name: string; size?: number \| undefined; }` | — | A file that is already saved, such as a logo, listed above the chosen files. |
| … | | | Plus 276 standard HTML and React attributes (`id`, `aria-*`, `data-*`, event handlers). |

#### DropzoneRejection

```ts
{ file: File; reason: "size" | "type"; }
```

## Invalid

`invalid` gives the drop area a red border and the file input `aria-invalid`; put the message in a FieldError under it.

```tsx
import { Dropzone, Field, FieldError, FieldLabel } from "@coditas-ai/sunset-ui"

export default function DropzoneInvalid() {
  return (
    <Field>
      <FieldLabel>Invoice</FieldLabel>
      <Dropzone accept={[".pdf"]} invalid />
      <FieldError>Attach the invoice as a PDF.</FieldError>
    </Field>
  )
}
```

## Your own button, compact and fill

`action` puts your own control in place of the "browse" link: it gets `browse`, which opens the file picker, so any Button works. `compact` makes the area one short row, for a field inside a form. `fill` grows the area to its container's height, for a page whose first step is an upload. `preview` shows a small thumbnail before each chosen image.

```tsx
import { Button, Dropzone, Stack } from "@coditas-ai/sunset-ui"

export default function DropzoneAction() {
  return (
    <Stack gap={4}>
      <Dropzone
        accept={[".pdf", ".docx"]}
        multiple={false}
        aria-label="Whitepaper"
        action={(browse) => (
          <Button variant="secondary" size="small" onClick={browse}>
            Browse
          </Button>
        )}
      />
      <Dropzone
        compact
        accept={["image/*"]}
        aria-label="Background image"
        prompt="Drop an image"
        action={(browse) => (
          <Button variant="secondary" size="small" onClick={browse}>
            Choose image
          </Button>
        )}
      />
    </Stack>
  )
}
```
