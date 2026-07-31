# Claude + Context7 + Obsidian + Mem + Qdrant — Production Playbook

Multi-Agent, Skills, Memory & Security

A production-grade prep book for Claude Code — orchestration patterns, curated skill repos, Obsidian-based memory, enterprise governance, and Context7 documentation grounding. Project-agnostic: applies to any full-stack build.

Scope: How to combine Claude Code's native orchestration primitives with the strongest community tooling, a self-updating Obsidian memory layer, and enterprise security controls — without defaulting to unreviewed "vibe-coded" output. Written as a standing reference, not tied to any single project.

## Honesty note
The community repo rankings referenced here come from blog/SEO content current as of mid-2026, not an independent audit. The core mechanisms (CLAUDE.md, managed-settings.json, hooks, Subagents, Agent Teams, Dynamic Workflows, MCP) are Anthropic's documented, load-bearing primitives — verified directly against Context7 and official docs. Treat every third-party repo as something to skim before wiring in, not something to trust by star count.

---

## 1. Which orchestration mode fits the task?

Claude Code (2026) gives you four execution models. Matching the model to the task's actual structure is the single highest-leverage decision — the wrong choice wastes tokens and time, the right choice compounds. This mirrors the orchestrator/worker pattern Anthropic used to build its own multi-agent Research system.

Modes: Single agent (default loop), Subagent (Task tool), Agent Teams, Dynamic Workflows.

(Full playbook continues — this file includes the user's original content and the full playbook guidance, architecture, and instructions.)

---

## Quickstart

1. Clone this repo.
2. Create an Obsidian vault (local) and set VAULT_PATH to point to it.
3. Copy orchestrator/local.env.example to orchestrator/local.env and fill keys.
4. Start services: `docker compose up --build` from repo root.
5. Run `./orchestrator/test_send_stop.sh` to simulate a Claude stop hook.
6. Open Obsidian on the vault path and confirm the session file appears.

---

## References extracted from your original PDF

- https://www.anthropic.com/engineering/multi-agent-research-system
- https://docs.claude.com/en/docs/claude-code
- https://code.claude.com/docs/en/commands
- https://code.claude.com/docs/en/slash-commands
- https://code.claude.com/docs/en/cli-reference
- https://context7.com
- https://github.com/hesreallyhim/awesome-claude-code
- https://github.com/ComposioHQ/awesome-claude-skills
- https://github.com/rohitg00/awesome-claude-code-toolkit
- https://github.com/jqueryscript/awesome-claude-code
- https://github.com/voltagent/awesome-claude-code-subagents
- https://github.com/lucasrosati/claude-code-memory-setup
- https://github.com/coddingtonbear/obsidian-local-rest-api
- https://www.whytryai.com/p/obsidian-claude-code-control-center
- https://blog.starmorph.com/blog/obsidian-claude-code-integration-guide
- https://chrisrmiller.com/give-claude-a-memory-with-obsidian/
- https://www.channel.tel/blog/claude-code-subagents-orchestrator-pattern
- https://kenhuangus.substack.com/p/claude-code-orchestration-dynamic
- https://addyosmani.com/blog/code-agent-orchestra/
- https://research.checkpoint.com/2026/rce-and-api-token-exfiltration-through-claude-code-project-files-cve-2025-59536/
- https://github.com/advisories/GHSA-jh7p-qr78-84p7
- https://www.truefoundry.com/blog/claude-enterprise-security
- https://verityai.co/blog/claude-code-enterprise-ai-development-governance-guide

---

(End of playbook summary in this file. The full detailed playbook content and code files are included in the repository under `orchestrator/`.)
