# Excalidraw CLI access

Use the official `@excalidraw/cli` package. The CLI calls Excalidraw+ MCP using
its own login, so agents with shell access do not need separate harness MCP
configuration. This guide was reviewed on 2026-12-02; use installed command help
and current schemas when details differ.

## Install once

Check for an existing installation and its MCP support:

```sh
excalidraw --version
excalidraw mcp --help
```

For a missing CLI, check `node --version`; the package requires Node.js 22 or
newer. Install from the official npm package using the user's package manager:

```sh
npm install -g @excalidraw/cli
```

For an older installation missing `mcp`, use `excalidraw update`, then recheck
help. Respect host installation permissions and project runtime constraints.
An existing compatible CLI needs no update on each task. See the
[official CLI](https://github.com/excalidraw/cli) and
[installation guide](https://plus.excalidraw.com/docs/cli).

## Reuse the login

For hosted work, run `excalidraw whoami` first. Reuse a working login for the
intended workspace. If authentication is missing or expired, start:

```sh
excalidraw login --web
```

The user completes sign-in, workspace selection, and consent in the browser.
When controlling that browser, use the host's manual-takeover mechanism before
asking the user to act. Resume after control returns, run `whoami` again, and
verify the requested scene or collection with a read. For a skill-editing or
setup-exploration request, complete the instructions without requiring live
account access.

The saved login is scoped to the API origin and local user configuration; it
is not automatically available on another machine, in a container, or under a
different OS user. The CLI refreshes its browser login. Existing harness OAuth
credentials are separate: do not copy tokens out of a harness or assume its
login proves CLI access. Leave existing harness connections in place unless
their removal is requested.

`whoami` reports the credential source. An `EXCALIDRAW_API_KEY` environment
override takes precedence over a saved login; diagnose a wrong workspace
without printing the key. For headless environments, use a key provided through
the host's secret mechanism. Keep credentials out of chat, command arguments,
the repository, and diagram records. See
[CLI configuration](https://plus.excalidraw.com/docs/cli/configuration).

## Discover and call MCP tools

```sh
excalidraw mcp instructions
excalidraw mcp tools --output table
excalidraw mcp schema create_mermaid_diagram
excalidraw mcp call create_mermaid_diagram --args-file /absolute/run/diagram.json
```

Build the argument file from the returned schema and the intended destination.
Use the same pattern for reads, edits, format guides, and layout checks.
Tool visibility reflects the CLI login's permissions. Read the server
instructions once per conversation and reuse schemas while unchanged.

For a preview, inspect `take_screenshot` and put its arguments in a file:

```sh
excalidraw mcp call take_screenshot --args-file /absolute/run/screenshot.json --out /absolute/run/diagram.png
```

Inspect the saved image. Without `--out`, image results go to a temporary file
whose path is reported on stderr. A write followed by `screenshotError` has
already changed the scene: retry the screenshot, not the write. Check saved
state before retrying any ambiguous write failure. See the
[CLI MCP guide](https://github.com/excalidraw/cli/blob/master/docs/mcp.md).

## Local files and exports

Use native CLI commands when they directly fit the task:

```sh
excalidraw mermaid /absolute/run/flow.mmd --out /absolute/run/flow.excalidraw
excalidraw render /absolute/run/flow.excalidraw --out /absolute/run/flow.png
excalidraw scenes render SCENE_ID --out /absolute/run/scene.png
```

Local `mermaid` and `render` work without an account; rendering uses a supported
installed browser. Hosted scene commands use the CLI login. Keep local-only
requests local. For portable exports, check command help for image assets and
format options, and reopen or inspect the resulting file as appropriate.

For lists, inspect pagination options before deciding an object is missing.
Keep machine-readable output separate from stderr diagnostics. See
[scripting and agents](https://plus.excalidraw.com/docs/cli/scripting).

## Recover within scope

- For an authentication failure, reconnect once and verify. Repeated failure
  needs diagnosis rather than a login loop.
- For denied access or a missing write tool, verify the workspace and report
  the missing permission. A missing scene can also mean restricted access;
  preserve the draft instead of creating a replacement on that evidence alone.
- Honor rate-limit delays. Preserve credentials during service errors, and
  inspect saved state before retrying a timed-out write.
- If installation or sign-in is blocked, continue preparing content independent
  of remote reads and report the pending step. Use an already connected MCP
  integration only when the CLI cannot run and destination access is verified.
