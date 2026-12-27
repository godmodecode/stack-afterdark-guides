# Stack Afterdark · Sharkly setup guide

## Your first AI team

Give three specialists a small job. Design a sign-in page using a disposable demo project and dummy data. Use the Reel’s rule. If the password is empty, show an error and send no request.

**What we checked** — This walkthrough follows Sharkly’s public documentation. We checked the setup sequence and feature limits. We did not connect a Computer, execute an Agent, verify a test result or merge any code. The Reel is illustrated.

### 1. Choose where the work runs

Read the [official quickstart](https://help.sharkly.ai/docs/quickstart) and [pricing information](https://sharkly.ai/pricing/). This guide is free. Model calls use a coding plan or API account connected to a Runtime. Check authentication, quotas and billing before assigning work. If the allowance is unclear, stop at the written plan.

- Open [Sharkly](https://sharkly.ai/) and choose a Space with restricted access. Use the desktop setup or select **Get started → Connect Computer** on the web. Run only the official connection command on a machine you control. Keep it private.
- A **Computer** hosts execution. A **Runtime** is a supported tool detected there, such as Claude Code or Codex. Open the Computer and check that it is online and the intended Runtime is available and authenticated. [Computer setup](https://help.sharkly.ai/docs/agent-and-computer/computers)
- Use a practice repository without real accounts, credentials or production access. Limit permissions and verify the working directory. Separate Git worktrees isolate edits but still share a host.

### 2. Define a reusable Agent

Open **Agents → Create Agent**. Set its role, Computer, Runtime and working directory. Start with one Agent. Give it instructions that apply on every run. Use a [Skill](https://help.sharkly.ai/docs/agent-and-computer/skills) for a reusable checklist. Put the one-off goal in the Task. [Agent settings](https://help.sharkly.ai/docs/agent-and-computer/agents)

| Role | Suggested assignment |
| --- | --- |
| Planner | List the empty, invalid and successful sign-in states. Flag open questions. |
| Builder | Implement the approved states with a local prototype and dummy inputs. |
| Tester | Design a test for each state. Separate checks you ran from checks you only proposed. |

### 3. Pick a model for one Task

Create a Task in the same Space. Give it a measurable goal, such as “With an empty password, show ‘Enter a password’ and send no request.” Open **Assignee**, find the Agent and use its model control if available.

Choose from the models its Runtime offers. The override applies to that Task. A pinned model may be read-only. Confirm provider costs before you assign. An eligible Task may start immediately. [Model selection walkthrough](https://sharkly.ai/blog/sharkly-model-per-task/)

### 4. Coordinate the team

For a single well-defined change, assign the Task to one Agent. For coordinated work, create a [Crew](https://help.sharkly.ai/docs/agent-and-computer/crews). Set the owner and visibility. Choose one leader Agent, add the relevant members, then give the leader a handoff rule.

**Example Crew instruction** — “Lead with the sign-in rules. After I review them, ask the builder for a patch and the tester for cases. Test the patch when ready. Return defects to the builder with the original rule. Bring me the diff and test evidence. Leave merging to me.”

For independent work, use separate Tasks and isolated Git worktrees when editing the same repository. Check Agent and Computer concurrency limits. Some runs may queue. The tester needs the patch before running its checks.

### 5. Review before merging

- Open the Task. Check run activity, blockers, changed files and the reported result. Inspect the diff and verify what the tests actually ran against.
- Try an empty password with a fake local submit handler. Check for the error and zero calls. Retest a filled form too. Require human approval in your repository’s merge rules if it must be enforced. Written instructions alone cannot enforce this.
- Keep secrets, personal data and production credentials out of Tasks and shared logs.

### Troubleshooting

- **Queued** — Check Task status, working hours, Computer connectivity and available concurrency. [Task execution](https://help.sharkly.ai/docs/agent-and-computer/agent-task-execution)
- **No model picker** — Check the Runtime’s available models and pinned configuration. Verify your provider access.
- **Crew appears quiet** — Check the leader’s availability and instructions. Members need a handoff. They do not all start automatically.
- **Tests cannot see changes** — Check the commit and worktree. Point the tester at a reviewed revision before trusting the result.
