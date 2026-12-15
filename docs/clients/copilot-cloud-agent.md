# GitHub Copilot Cloud Agent (Coding Agent) and Code Review: Not Supported

**EIM cannot be used with the GitHub Copilot cloud agent.** GitHub's documentation says that for MCP servers configured in repository settings or custom agent profiles, Copilot cloud agent and Copilot code review "do not currently support remote servers that use OAuth for authentication and authorization." EIM requires OAuth and issues no API keys, so there is no supported setup.

Use [VS Code](vscode.md) or [GitHub Copilot CLI](copilot-cli.md) (OAuth for EIM unconfirmed there) or another client from [README.md](README.md).

Verified 2026-12-15 against https://docs.github.com/en/copilot/how-tos/use-copilot-agents/cloud-agent/extend-cloud-agent-with-mcp (Limitations section)
