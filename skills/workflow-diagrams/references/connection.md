# Connect Excalidraw+

Verified against the official documentation on 2026-12-02. Discover the current
host capabilities and tool schemas at use time; recheck the linked docs if
authentication or tool behavior differs.

## Select the right endpoint

| Service | Endpoint | Use |
| --- | --- | --- |
| Excalidraw+ | `https://api.excalidraw.com/api/v1/mcp` | Saved workspace diagrams; OAuth or API key |
| Open-source Excalidraw MCP App | `https://mcp.excalidraw.com` | Diagram views; separate from Excalidraw+ workspace access |

Sources: [Excalidraw+ MCP](https://plus.excalidraw.com/docs/mcp) and the
[official open-source server](https://github.com/excalidraw/excalidraw-mcp).
Choose the first endpoint for this skill's default workflow. The open-source
server's checkpoints and export links are not Excalidraw+ workspace saves.

## Reuse or connect

1. Search available tools for Excalidraw. If the host has a plugin directory,
   look there before saying no integration exists. Inspect the selected
   connection's endpoint and capabilities without printing credentials.
2. Try a read of the supplied scene or intended collection. A successful read
   establishes access to that target. If several connections exist, retain the
   one that can read it; never replace another workspace's connection to guess
   at access.
3. For a missing connection, use the host's supported MCP setup. For an expired
   OAuth connection, start its sign-in flow once. The user completes account
   sign-in, workspace selection, and consent. If browser automation is in use,
   invoke its manual-takeover mechanism before asking the user to act there.
   Wait for the user to return control before continuing browser work.
4. Refresh the tool catalog after connection, then repeat the target read.
   Verify write capability from the available tools and permissions; do not
   create a throwaway scene solely to test access.

OAuth is scoped to a selected workspace and the user's role. It exposes drawing
tools, while administrative tools need an API key. MCP OAuth uses Client ID
Metadata Documents rather than dynamic client registration. See
[auth and permissions](https://plus.excalidraw.com/docs/mcp/auth-and-permissions).

## Codex setup

Inspect `codex mcp --help` and configured server names first. Reuse a matching
entry. For a new connection, choose an unused name, such as `excalidraw-plus`:

```sh
codex mcp add excalidraw-plus --url https://api.excalidraw.com/api/v1/mcp
```

If adding it did not complete authentication, or an existing OAuth connection
needs sign-in:

```sh
codex mcp login excalidraw-plus
```

Use the actual configured name in later commands. OAuth should reuse the host's
stored credentials on subsequent tasks. Configuring the server does not guarantee
that this chat immediately gains its tools: refresh through the supported host
mechanism, or state that a new session is needed. Do not claim connection until
a provider read succeeds.

These commands configure the MCP client, not the skill package. A skill's
`agents/openai.yaml` dependency advertises the server but does not perform setup
or consent. Instructions for other hosts are in the official
[getting-started guide](https://plus.excalidraw.com/docs/mcp/getting-started).

## API-key fallback

Prefer OAuth for interactive work. If the client lacks compatible OAuth, use a
key supplied through the host's secret mechanism. A personal key acts as its
user; a workspace key cannot access that user's private collection. A collection
key can restrict work to selected collections. See
[API authentication](https://plus.excalidraw.com/docs/api/authentication).

For Codex versions exposing `--bearer-token-env-var`, a new key-based connection
can refer to an environment variable rather than embedding the key:

```sh
codex mcp add excalidraw-plus --url 'https://api.excalidraw.com/api/v1/mcp?toolsets=drawing' --bearer-token-env-var EXCALIDRAW_API_KEY
```

This variant expects the raw token in `EXCALIDRAW_API_KEY`; the client supplies
the Bearer scheme. Ensure it is available to the process running the MCP client.
Do not overwrite an OAuth entry with this alternative or ask for keys in chat.
Keep tokens out of the repository, command arguments, logs, and diagram index.
An Excalidraw CLI login and a browser session do not establish MCP authorization.

## Recover within scope

| Result | Next step |
| --- | --- |
| `401` | Reconnect OAuth once, or have the user refresh the configured key. Repeated failure needs investigation, not a login loop. |
| `403` or missing write tool | Check destination and permissions. Report the missing access; preserve the draft. |
| `404` on a supplied ID | Check the selected workspace and connection; restricted access can conceal the object. Do not create a replacement on that evidence alone. |
| `429` | Honor the server's retry delay. |
| `5xx` or timeout | Preserve credentials. For a write, inspect saved state before retrying. |
| Unsupported OAuth registration | Check client support for CIMD, or use the API-key fallback. |

When access remains blocked, continue preparing local content that does not
depend on remote reads. Report the precise pending step; never substitute a
public upload for a private workspace save.
