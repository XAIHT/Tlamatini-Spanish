<!-- Tlamatini Author Banner — Angela López Mendoza -->
# Markdown en las pestañas del Canvas

> Última versión publicada: **[v1.102.0-beta.1](changes/2026-12-05-v1.102.0-beta.1.md)**.

## Archivos legibles con controles aislados — 1.92.4

Un archivo Markdown legible no se rechaza sólo por contener un carácter de control aislado, como un timbre o retroceso introducido al escapar una ruta. Se conservan los bytes, la BOM y los finales de línea. La decodificación sigue siendo estricta: un NUL decodificado, contenido dominado por controles o una codificación malformada se rechaza antes de sustituir el lienzo. Consulta [edición y guardado](canvas-editing.md).

**Views → Canvas** keeps this document and its viewer alive while hiding the pane. Opening a document shows the pane again. **Views → Reset layout** restores both panes and their sizes without clearing the document or context. See [v1.85.0](changes/2026-10-16-v1.85.0.md).

Written 2026-10-11 as a local source change; committed in `880a335e` (2026-10-12) and shipped in the published `v1.82.0` release.

Open, Refresh, dropping a file onto the canvas, generated-file links, and
Context → Set file as context recognize `.md` and `.markdown`, including
uppercase extensions. Both extensions were already in the shared file filter.
Markdown opens in Preview; Source opens the full editable source buffer with line numbers.
Since v1.85.0, [Refresh](canvas-refresh.md) rereads the same
file without another selection, preserves the chosen view and reading position,
and reports unchanged content without rerendering it.
The preview uses the existing Tlamatini fonts, colors, surfaces and splitter.

The renderer supports CommonMark and GitHub-flavored Markdown: headings,
paragraphs, emphasis, strikethrough, links, images, nested lists, task lists,
blockquotes, fenced/indented code, tables, rules, escapes and safe embedded HTML
such as expandable details. Known code languages use the existing highlighter.
Tables and code scroll within their own frames; long documents are not truncated.
Math, Mermaid and other Markdown dialect extensions are not added by this change.

Choose folder resolves relative images and links to other Markdown files using
the browser's selected files. Select the document folder or a common parent;
the renderer finds the document's directory when its filename is unique. Files
remain on the device. Linked Markdown retains that folder selection, including
parent-relative paths. External web links open separately. Relative URLs never
navigate to application endpoints. Remote images load with no referrer.

Copiar y Usar como contexto leen el código Markdown, no el texto aplanado de la
vista previa. La selección de contexto es explícita y puede combinar este
documento con otros; abrirlo o activarlo no envía automáticamente su contenido.
Since the 2026-10-21 source change, Source is editable with undo/redo and search;
Preview reflects the edits through the existing sanitizer. Save writes the edited
source with the original encoding/BOM and line endings, while unedited files keep
their exact bytes. Native Save As can choose a folder outside Downloads. See
[canvas editing](canvas-editing.md).
El Markdown generado se guarda como UTF-8. Cada pestaña conserva Vista previa o
Source, su selección, historial de deshacer, posición y recursos autorizados.
Cambiar de pestaña libera las URL de imágenes de la vista suspendida y las vuelve
a crear a partir de sus recursos conservados al regresar; no descarga de nuevo
archivos locales ni pierde la carpeta elegida. Abrir otro documento conserva la
pestaña anterior. **Limpiar canvas** cierra solo la activa y pide confirmación
si contiene cambios sin guardar.

Editar o Actualizar desde disco deja la captura de contexto anterior hasta pulsar
**Actualizar contexto**; Guardar no la cambia. Cerrar la pestaña tampoco elimina
una captura seleccionada: quítala en la franja **Contexto del chat**.
Texto, código, PDF y flujos conservan sus rutas especializadas. Consulta
[edición y contexto](canvas-editing.md) y [el contrato de pestañas](changes/2026-11-21-canvas-document-tabs.md).

`agent_page_markdown.js` uses locally vendored Marked 18.1.0 and DOMPurify 3.4.16.
The sanitizer allowlists HTML and attributes, scopes IDs, removes document classes
and active markup, and restricts resource protocols. Parsing does not depend on a
CDN. `scripts/vendor_frontend.py` pins archive integrity, licenses and per-file
receipts; runtime and self-modify snapshot contracts include both libraries.
The static cache suffix was `-markdown-canvas-1` when it shipped.

## Visible verification

Follow [the visible-execution policy](../TestsVisiblesAndVisibleExecutionFromClaude2Codex.md).
From a verified visible foreground PowerShell `-NoExit` console titled
`Tlamatini Markdown Canvas - Visible Development`, run
`python -u scripts/markdown_canvas_visible.py`. Headless flags are refused.

The harness uses an isolated database/account in `Temp/markdown-canvas-visible`,
collects static assets, verifies every collected source byte, starts the real
source page on port 8875, and launches Chrome with `headless=False`.
It pauses at `browser-waiting.png`: inspect that full-desktop Shoter capture and
confirm the actual browser is visible before creating `browser-visible-confirmed`.
Monitor console output live throughout the run.

The suite exercises formatting, local resources, keyboard view switching,
clipboard, byte-exact downloads, long/empty files, drag/drop, unsafe markup,
text/code/PDF transitions, clearing, stale reads, linked documents, generated
content, native resizing/zoom and both context actions. Only the model WebSocket
transport is captured; this suite does not invoke a model or certify RAG ingestion.

Each checkpoint writes a full-desktop screenshot and updates
`Temp/markdown-canvas-visible/run-N/SUMMARY.html`. `final-result.json` records the
latest outcome. Chrome stays open for live review. `rerun.confirmed` repeats the
checks after a repair; `close.confirmed` ends the harness and reports its exit code.
The console remains open. This source validation does not certify a frozen build.

Verified on 2026-10-11: **30/30 visible browser checkpoints passed** in `run-7`.
The final run measured native Chrome zoom from devicePixelRatio 1.5 to 1.875
(125%) and verified its reset. Browser JavaScript errors: zero. JavaScript lint
reported zero errors (650 existing warnings); all 58 scripts parsed. Python
syntax and `git diff --check` passed. All 438 source static assets matched the
collected bytes. Full evidence: `Temp/markdown-canvas-visible/run-7/SUMMARY.html`;
live transcript: `Temp/markdown-canvas-work/10-checks-and-visual.log`.
