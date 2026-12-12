# Nymrel universal plugin

## Connect to Nymrel for free

Add `https://mcp.nymrel.com/mcp` as a **Streamable HTTP** server in a compatible MCP client. Save the connection and refresh the tool list. No local package or API key is required for the four public tools.

- **Public** — audit one public webpage, explore domain names, check golf club carry gaps or evaluate the opening of a short video transcript.
- **Nymrel Remote** — seven additional read-only tools require OAuth and a paired device. They list devices and directories, inspect file metadata, read files, search filenames and content, and retrieve read results. Discovering a tool does not grant access to files.

For clients supporting the repository’s [Claude Code project configuration](.mcp.json), merge the `nymrel` entry into your existing `mcpServers` map. Other clients may use a URL field or a different configuration format.

```json
{
  "mcpServers": {
    "nymrel": {
      "type": "http",
      "url": "https://mcp.nymrel.com/mcp"
    }
  }
}
```

To check the connection, ask your assistant to call `nymrel_golf_bag_gap` with 7, 8 and 9 iron carries of 155, 140 and 130 yards. Check the tool result for an average gap of 12.5 yards.

On December 11, 2026, direct MCP discovery returned 11 tools and no resources or prompts. All four public calls succeeded. This check did not exercise private OAuth, verify every client or establish directory publication. The [registry entry](server.json) identifies this hosted service as `io.github.nymrel/nymrel`. The separate [MCP Hub](https://github.com/nymrel/nymrel-mcp-hub) runs locally over stdio.

## Start with one workflow

- **Try a supplied setup problem offline:** [MCP Preflight](resources/oss-discovery/mcp-preflight/README.md) turns a synthetic configuration and log into a readable report and structured JSON. Python 3.10+ is the only requirement. It connects to no service and needs no account or credentials.
- **Reuse an agent workflow:** the [Workflow Starter Kit](resources/workflow-starter-kit/README.md) provides standalone skills and synthetic examples.
- **Use hosted tools:** follow the host setup below only after current service availability and that host's acceptance are confirmed.

Preflight is a validation prototype, not a live connection test. Its [five-case pilot](resources/oss-discovery/mcp-preflight/validation/README.md) keeps human comprehension and repeat use separate from automated checks; those human outcomes remain unmeasured.

## Public workflow resources

The [Nymrel Workflow Starter Kit](resources/workflow-starter-kit/README.md)
contains two standalone skills—Evidence Workspace and Capability Adoption—and
a Material Change Digest template. It includes offline code, synthetic examples,
and an explanation of how we use each workflow. This source preview works
independently of the hosted Nymrel connection; see its release notes for checks
and publication boundaries.

[Download the standalone source kit](resources/releases/nymrel-workflow-starter-kit-0.1.0.zip)
([SHA-256](resources/releases/nymrel-workflow-starter-kit-0.1.0.zip.sha256)).

One installable Nymrel front door for ChatGPT and Codex, with a compatible
Claude package and one hosted MCP service.

## Tag Nymrel

After installation and current host acceptance, start a new conversation and tag `@Nymrel`:

- `@Nymrel turn this idea into a build brief.`
- `@Nymrel audit https://example.com and prioritize the fixes.`
- `@Nymrel help me choose the right service for this business.`

The `nymrel-studio` skill handles client discovery and creates a scoped brief
without pretending it was sent. The `nymrel-website-audit` skill and hosted MCP
tools handle the production read-only workflows. A future authenticated handoff
can submit approved briefs and return client status through the same tag.

Historical operator acceptance in ChatGPT and Codex does not establish current
service availability. Public availability requires OpenAI directory review and
publication; a local installation or developer-mode connection is not public
distribution. Offline resources above do not depend on that connection.

## Host bindings

- ChatGPT app: the `.app.json` file binds the installed plugin to the registered Nymrel app.
- Portable plugin: `plugin.json` and `mcp.json` declare Agent Plugins 1.0 metadata and the existing hosted connection; both skills and the existing app binding are preserved.
- Codex plugin: the `.codex-plugin/plugin.json` compatibility manifest discovers both skills, the app, and remote MCP configuration.
- Claude plugin: the `.claude-plugin/plugin.json` manifest discovers the remote MCP configuration; Claude publication remains separate.
- MCP: every host connects to `https://mcp.nymrel.com/mcp` through the root `.mcp.json` file.

The hosted service is the source of truth for production tools. The TypeScript
server in this folder remains a local development harness for the polished
Website Audit widget; it is not the production MCP endpoint.

The hosted Python service now also contains a separately activated audit app,
explicit public result schemas, and resumable-read guidance. Its view consumes
the real hosted result shape; it does not depend on the TypeScript harness.
See [the implementation record](docs/chatgpt-workflow-adoption-2026-09-29.md).

The public tool workbench adds a shared view for all four tools, with global
and thread entrypoints, browser display preferences, and explicit sharing of
results into conversation context. It uses the existing APIs and makes no
data-tool call on launch. `NYMREL_TOOLS_UI_ENABLED` is independently disabled
by default pending host acceptance. See [the extension record](docs/plugin-extensions-2026-09-30.md).

## Website audit scope

- Audits one public HTTP(S) page plus conventional discovery files on the same origin.
- Performs read-only technical checks. It does not log in, crawl private pages, change the target site, or claim legal/compliance certification.
- Blocks local, private, link-local, reserved, credential-bearing, and non-web targets before fetching.
- Returns useful structured data and text even when the host does not render the widget.

## Local widget development

```powershell
fnm use (Get-Content .node-version)
corepack npm@11.19.1 ci
corepack npm@11.19.1 run verify
corepack npm@11.19.1 audit --audit-level=high
corepack npm@11.19.1 audit --omit=dev --audit-level=high
corepack npm@11.19.1 start
```

The repository pins Node 24.20.0 and npm 11.19.1 while continuously proving
compatibility on Node 22.22.0 and 24.20.0. Install scripts are denied unless an
exact package version appears in `allowScripts`; the current reviewed set is
only `esbuild@0.28.2`.

The HTTP MCP endpoint is `http://127.0.0.1:8787/mcp`. A standalone widget preview is available at `http://127.0.0.1:8787/preview`.

For stdio-only development hosts, build first and launch `node dist/server.js --stdio` directly. The packaged `.mcp.json` intentionally points at the live HTTPS endpoint.

## Public production tools

- `nymrel_audit_website`
- `nymrel_find_domain`
- `nymrel_golf_bag_gap`
- `nymrel_social_clip_score`

These four credential-free, read-only tools are implemented against the Nymrel API.
Their current live availability and acceptance in each host require separate
evidence; repository source is not that evidence. Trade evaluation, permit lookup,
and studio intake remain outside the public catalog until their provider or
authorization contracts are production-ready.

The hosted source also includes an activation-held private-handoff adapter for
approved clients. It keeps `@Nymrel` as the invocation surface while requiring
OAuth and server-side project allowlists for submit/status calls. The production
code path is pinned to an RS256 OAuth issuer and the exact MCP audience, but the
feature remains disabled until a Nymrel-owned AuthKit tenant, tester subjects,
dedicated storage, and production canaries satisfy the release gate. See
`hosted-mcp/README.md` for the activation boundary.

The deployable source for `https://mcp.nymrel.com/mcp` lives in `hosted-mcp/`. The deployed catalog includes the four public tools above and seven OAuth-protected Remote reads. Other vendored API contracts do not imply public availability.

## Validation levels

- Static contract: plugin manifest, exact tool metadata, MCP Apps resource metadata, and eight review evals.
- Compile/unit: `npm run check` and `npm test`.
- Runtime: `npm run build && npm run test:mcp` starts the real HTTP server, connects an MCP client, and verifies tool/resource discovery.
- Hosted runtime: Python 3.13 runs the pinned FastMCP service through compile,
  Ruff, packaging, OAuth, review-case, and dependency-audit gates on Linux and
  Windows.
- Live public fetch: `npm run test:live` audits `https://example.com`; use only when outbound network proof is wanted.
- Host: connect the deployed HTTPS `/mcp` endpoint in ChatGPT Developer Mode, invoke `@Nymrel`, and run the prompts in `evals/review-cases.json` (six positive, four negative, one negative per public tool).

## Publication boundary

OpenAI now uses one universal plugin directory for supported ChatGPT and Codex
surfaces. The Nymrel package has the required manifest, registered app binding,
skills, production MCP URL, review cases, and publisher links. It is not public
until the OpenAI submission portal records an approved, published version.

Refresh the installed ChatGPT tool catalog before submission and compare it
with the deployed endpoint. The 2026-09-29 production probe found four public
tools plus seven OAuth-protected Remote read tools; it found no UI resources.
The new audit app remains disabled by default until target-host acceptance.
Anthropic review remains separate.

See `CONTRIBUTING.md` for the complete local gate and `SECURITY.md` for private
vulnerability reporting. GitHub Actions execution is separate evidence: a
local pass does not imply that a hosted workflow, deployment, or directory
review has completed.
