---
name: workflow-diagrams
description: Create, find, edit, export, and maintain diagrams from the current conversation and project context through the Excalidraw CLI, with Excalidraw+ as the default workspace. Use for architecture maps, process flows, sequence or data diagrams, visual explanations, Excalidraw setup, and keeping saved diagrams aligned with source changes. Route executable statecharts and invariant checks to Stately; honor an explicitly requested provider or format.
---

# Diagrams

Use the `excalidraw` CLI for ordinary diagrams and their saved, editable source
in Excalidraw+. Its `mcp` commands provide the drawing tools through one CLI
login shared by agents running under the same local user and configuration.
This skill coordinates provider selection, connection, creation, revisions,
and maintenance. It does not run a background watcher.

## Start from the current context

A bare `$workflow-diagrams` invocation means: diagram what we are working on.
Use the latest concrete user intent, the conversation's active subject and
decisions, and relevant supplied or selected artifacts to choose the subject.
Use the active project's code and documentation as evidence where relevant;
the working directory alone does not override the conversation's subject.

If the conversation is revising an existing diagram, continue that revision.
Otherwise choose one useful diagram that explains the active subject, infer
its audience and level of detail, briefly state what you will draw, and proceed
through creation and verification. Acknowledging that the skill loaded is not
the requested result. Requests specifically to configure, debug, or edit the
skill itself remain those tasks.

When the conversation supplies too little context, inspect the available
project overview and task-relevant files before asking. Ask a focused question
only if no useful subject emerges or materially different subjects remain
equally plausible. Name those alternatives using the context you found, rather
than asking the user to repeat an already established subject.

## Choose the provider

- Follow an explicit provider, supplied document, or native output format.
  Editing an existing Stately model stays in Stately; editing an Excalidraw
  scene stays in Excalidraw unless migration is requested.
- Default new architecture maps, process flows, sequence diagrams, data models,
  and visual explanations to Excalidraw+.
- For executable statecharts, simulation, or invariant checking, use
  [workflow-stately](../workflow-stately/SKILL.md). An ordinary flowchart does
  not require an executable model. An Excalidraw illustration of a checked
  model is a derived view; retain the Stately model and checking evidence.
- Keep an explicit Mermaid, SVG, local-only, or free Excalidraw request in that
  format or environment. For data plots, slide decks, or product UI, use the
  relevant task workflow rather than treating everything visual as a diagram.

## Use the CLI

Prefer the CLI even when the harness exposes Excalidraw MCP tools. Check
`excalidraw --version` and `excalidraw mcp --help`, then use
`excalidraw whoami` to verify the active identity and workspace for hosted work.
For installation, login, command examples, or recovery, read
[connection.md](references/connection.md). Local conversion and rendering need
no login.

Read `excalidraw mcp instructions` once per conversation, then discover operations
with `excalidraw mcp tools`. Inspect only the needed definitions with
`excalidraw mcp schema <tool>`. Execute them with
`excalidraw mcp call <tool> --args-file <file.json>` using the current schema.
Keep quoted or multiline drawing content in a JSON file rather than shell
arguments. Inspect the command's exit status and result before continuing.

Use the selected workspace and collection from the request, existing scene, or
project record. Ask for the destination only if it remains ambiguous. A private
destination must be verified as supported by this login. Confirm access with a
narrow read of the target scene or collection before updating it.

If the host cannot execute the CLI, use an already connected Excalidraw+ MCP
integration with equivalent capabilities and verified destination access. Set
up a harness-specific connection only when explicitly requested. An access
failure does not justify moving the drawing to a public provider.

## Typography and legibility

Apply these rules to new diagrams and to text being revised. Follow an explicit
style reference; for a targeted edit, match the existing diagram's typography
unless a broader restyle is requested.

- **Choose a coherent font system.** Default to Nunito (`fontFamily: 6`) for
  clean technical diagrams. Use `style: "clean"` with diagram generators that
  support it. Use Excalifont (`5`) for an intentional sketch style and Comic
  Shanns (`8`) only for code, paths, or identifiers. Use one family for prose
  and at most one additional family for code. Keep titles in the prose family;
  a decorative display face needs an explicit visual reason.
- **Use supported typography.** Verify family values and fields against the
  current format guide and tool schema. For a requested custom font, discover
  it through `search_fonts` when available and verify its glyph coverage and
  support in the intended renderer. Set font choices explicitly; do not rely
  on a browser's default font or invent CSS weight/tracking fields the tool
  does not support. Use size and spacing for hierarchy when weights are absent.

Use this default scale for a diagram displayed at approximately 1200 px wide.
These are scene-unit starting values; check the resulting on-screen sizes.
Use only the roles the diagram needs and keep equivalent roles consistent.

| Role | Default size |
| --- | --- |
| Main title | 32 |
| Group or section heading | 24 |
| Node label or body | 20 |
| Edge label | 18 |
| Secondary note or source | 16 |

- **Keep text readable.** Text must remain at least 16 px at the intended
  display size. Shorten labels, enlarge boxes, or split a dense diagram into
  frames before shrinking text. Increasing PNG resolution does not fix small
  text when the image is displayed at the same width.
- **Give text room.** Aim for one or two lines per node. Put longer explanations
  in adjacent notes. Use 16–24 scene units of padding around 20-unit body text,
  with consistent insets on comparable shapes. Use the font's native line
  height and remeasure after changes to text, size, or family. Widen or reflow
  containers when labels collide or wrap awkwardly.
- **Align and phrase consistently.** Use sentence case while preserving proper
  names, acronyms, and exact code identifiers. Center short node labels; left
  align multiline explanations. Keep edge labels horizontal and clear of lines
  and arrowheads. Use a shared alignment for labels serving the same role.
- **Use contrast deliberately.** Text needs at least 4.5:1 contrast against its
  actual background. Default to `#1e1e1e` on pale fills and `#343a40` for secondary
  text; use a suitable light text color on dark fills. Set label text color
  separately from a pale or colored shape outline. Measure uncertain color
  combinations, including the final background of transparent exports.

For generated content, inspect the saved text and correct font, size, or label
color through supported edits before delivery. Prefer the `label` helper for
bound text so the provider remeasures and preserves its relationship to the
shape. Any font substitution, missing glyph, clipped line, unreadable caption,
or inconsistent role size is a defect to fix or explicitly report. Inspect the
actual preview and each requested export; font settings alone do not prove
that the final renderer used them.

## Create or revise

1. Ground the chosen subject in its source of truth: supplied content, an
   existing drawing, a model, or specific code and docs. For code-derived
   diagrams, inspect the relevant paths and distinguish observed behavior from
   assumptions.
2. Resolve an existing scene from its exact link or saved identifier. Otherwise
   search the intended collection and follow pagination before declaring it
   absent. Similar titles are candidates, not proof of identity. Read the scene
   and affected content before updating it.
3. Choose a generation or editing operation from the live tool schema. Read the
   provider's format guidance when required. Prefer semantic diagram input for
   new graphs and focused element edits for local changes. Keep labels editable
   and arrows attached to their shapes. Check whether the requested diagram
   type is converted to native elements or flattened into an image.
4. Keep the scene's identity and preserve unrelated content, layout, annotations,
   and manual edits. Read generated source and current elements before
   regenerating. Excalidraw's `replaceDiagramId` rebuilds that diagram and
   discards manual edits within it: use focused edits, reconcile those edits,
   or create a clearly identified revision when replacement would lose work.
5. Inspect write results, warnings, and the saved content, including the
   typography rules above. Render a preview at the intended display size and
   check labels, direction, grouping, legibility, clipping, and the requested
   change. Correct defects, then inspect the revised output. A successful write
   alone establishes persistence, not visual correctness.

Use the server's current [tool reference](https://plus.excalidraw.com/docs/mcp/tools)
for operation-specific behavior; avoid copying entire schemas into prompts.
Capture returned scene and diagram IDs and URLs instead of constructing links.
Return the existing access-controlled editor link. Public sharing, invitations,
workspace administration, and deleting whole scenes need a request for those
actions; ordinary diagram edits do not imply them.

If a write conflicts, reread and reapply the intended change to the current
scene. If a call times out or partly succeeds, inspect the returned scene ID
and saved content before retrying; a failed create-and-draw call may have
already created a scene. Stop after a second conflict or an unresolved ambiguous
write, keep the proposed change, and report what remains uncertain.

## Maintain diagrams across tasks

For a request to keep project diagrams current, use the project's existing
diagram index. If none exists, create `docs/diagrams/index.md` in the project
being documented. One entry per managed diagram records:

- Purpose, provider, workspace/collection, exact editor URL, and persistent
  scene/model ID; include diagram/frame IDs when a scene has multiple diagrams.
- Canonical editable source and any local exports. For a Stately-derived view,
  identify the model as the behavioral authority.
- Source paths, relevant symbols or document sections, and the last reviewed
  source revision. For uncommitted inputs, note that basis and a content hash;
  a commit alone does not identify dirty working files.
- Last verified provider revision when exposed, assumptions, and pending work.

Record identifiers and source references, never credentials or embedded access
tokens. A one-off sketch needs no project index.

On a maintenance request, read the index, current source, and current drawing.
Update only diagrams affected by the change, preserving edits made since the
previous review. If a recorded source was moved or removed, resolve its successor
or mark the diagram stale; do not silently erase it. Refresh exports and the
index only after verifying the save. Mark blocked updates pending with their
reason. Never call a diagram current merely because its timestamp changed.

## Deliver

Show the diagram through a native preview or image when available, and link its
editable source. For requested portable output, include a native `.excalidraw`
file and/or the requested SVG/PNG; retain image assets needed to reopen the
native file. Verify exports separately from the hosted scene.

Report what was created or changed, where it is saved, and any missing check or
pending sync. If access or rendering is unavailable, preserve the prepared
content and identify it as an unsaved draft or uninspected render. A skill file
or connection configuration is not evidence of a successful provider login.
