# Stack Afterdark · Herdr setup guide

## One desk, several coding agents

A practical starting layout for Herdr’s terminal edition (TUI). The steps below follow the official documentation. We checked the commands and shortcuts against the docs. We did not install Herdr or run a live multi-agent session for this guide. The Reel uses illustrations.

### 1. Install the terminal edition

Start at the [official stable downloads](https://github.com/herdrdev/herdr/releases/latest) or the [installation guide](https://herdr.dev/tui/docs/install/). Choose the build for your operating system and processor. Skip installation if you already have Herdr.

- **Windows x64** — Download `herdr-windows-x86_64.zip`. Extract the whole archive into a permanent folder. Keep the runtime files beside the executable. Open PowerShell in that folder and run `.\herdr.exe`. Add the folder to your user PATH if you want to run `herdr` from anywhere.
- **macOS** — With Homebrew, run `brew install herdr`. For manual downloads, choose `herdr-macos-aarch64` for Apple silicon or `herdr-macos-x86_64` for Intel.
- **Linux** — Choose `herdr-linux-x86_64` or `herdr-linux-aarch64`. To install the x86_64 binary from your download directory, use the commands below. Substitute the ARM filename on aarch64. Check for an existing install before copying.

```sh
mkdir -p "$HOME/.local/bin"
install -m 755 herdr-linux-x86_64 "$HOME/.local/bin/herdr"
```

Run `herdr` from a new terminal if it is on PATH. You may reconnect to an existing session. Check the focused pane before typing.

### 2. Organise by project

Use one workspace per project. In a disposable project without secrets, open a tab for development. Right-click a pane to split it. Drag the divider to resize. Press **Ctrl+B**, release, then **c** for a separate logs tab. Use **Ctrl+B**, then **w** to navigate workspaces. [Quick start](https://herdr.dev/tui/docs/quick-start/) · [Default shortcuts](https://herdr.dev/tui/docs/keyboard/)

### 3. Run two coding agents

Start one installed agent in each empty shell, for example `codex` in the first pane and `claude` in the second. Use your own authorised accounts and check provider costs first. Herdr does not include agent subscriptions.

- Ask one agent to trace how a request reaches the response. Ask the other to identify missing test cases. Begin with read-only tasks.
- Separate panes can edit the same files. For concurrent changes use separate worktrees or clearly divide ownership.

### 4. Find the agent waiting for you

Read the sidebar, then open the pane to see the actual prompt. A blocked state can surface on its tab and workspace. [How agent detection works](https://herdr.dev/tui/docs/agents/)

| Status | Next action |
| --- | --- |
| Blocked | Read the question or approval request. Check the proposed action before deciding. |
| Working | Let the task continue or inspect progress in its pane. |
| Idle | Check the prompt. An unfamiliar question can be missed. |
| Done | Review the changes and run appropriate checks. |

In a spare shell in the same session, inspect active agents and panes. Replace PANE_ID with the current pane ID to wait up to a minute for a blocked state. The wait sends no input or approval. [CLI reference](https://herdr.dev/tui/docs/cli-reference/)

```sh
herdr agent list
herdr pane list
herdr agent wait PANE_ID --until blocked --timeout 60000
```

### 5. Detach and reconnect

Press **Ctrl+B**, release, then **q**. The client detaches while the server keeps the terminals running. Run `herdr` on the same host to return to the default session. For a named session, use the original session name. A reboot interrupts running processes even if a layout can be restored. [Session restore](https://herdr.dev/tui/docs/session-state/)

### Troubleshooting

- **Command missing** — Reopen the terminal and check PATH. On Linux try `~/.local/bin/herdr`. On Windows check the full extracted folder and its runtime files.
- **Agent missing or idle unexpectedly** — Check that the agent runs in the intended pane, inspect the live prompt and confirm support for your version. A timeout establishes only that the wait expired.
- **Assistant cannot see Herdr** — Start it in a Herdr-managed pane. The [Herdr skill](https://herdr.dev/tui/docs/agent-skill/) requires a genuine `HERDR_ENV=1` session. Never set the flag to bypass that check.
- **Wrong workspace after reconnecting** — Confirm the host, user and session before launching new jobs. Keep session details, tokens and terminal transcripts private.
