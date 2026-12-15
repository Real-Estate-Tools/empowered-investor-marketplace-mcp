# Claude (Web, Desktop and Mobile)

Add Empowered Investor Marketplace (EIM) to Claude as a custom connector. Connectors are stored in your Claude account, so one setup covers the web app and the desktop and mobile apps signed in to the same account.

## Requirements

- Custom connectors are available on Free, Pro, Max, Ultra, Team and Enterprise plans. Free accounts are limited to one custom connector.
- On Team and Enterprise, an Owner (or Primary Owner) must add the connector first in Organization settings > Connectors. Members then connect individually.
- Claude reaches the server from Anthropic's cloud, so it must be public on port 443. The EIM URL is.
- The official docs describe one set of steps (through claude.ai) and do not list separate desktop or mobile steps. Adding a connector from the mobile apps is not confirmed in official docs as of 2026-12-13; add it on the web or desktop app and it appears in your account.

## Connect

1. Open Customize > Connectors.
2. Click **+ Add**, then **Add custom connector**.
3. Enter the URL and click **Continue**:

   ```
   https://empoweredinvestormarketplace.com/app/mcp
   ```

4. Confirm the name (for example "Empowered Investor Marketplace").
5. Choose **OAuth** as the sign-in method. Leave the client choice on the default (Claude's OAuth client or automatic registration). Do not enter a client ID or secret; EIM registers clients automatically.
6. Click **Add**.

Team and Enterprise Owners: Organization settings > Connectors > Add > Custom > Web, then the same URL.

## Sign In

Click **Connect** on the connector. A browser window opens at EIM. Log in, or sign up for a free investor account, then review the requested scopes and click **Approve**. Claude then lists the connector's 10 tools.

Access tokens refresh silently. You approve again only after 90 days unused or after you disconnect at <https://empoweredinvestormarketplace.com/app/account/connected-apps>.

Write tools (`create_hot_sheet`, `update_hot_sheet`) change your saved hot sheets. Claude's docs say Research runs connector tools without approval, so turn off the two write tools in the "Search and tools" menu before using Research. Only choose "Allow always" for tools you trust.

## Skills

Custom skills work on Free, Pro, Max, Ultra, Team and Enterprise plans and need code execution ("Create and edit files") turned on.

1. Zip each skill folder (`eim-property-search`, `eim-property-proforma`, `eim-hot-sheet-builder`, `eim-compare-properties`). The folder name must match the skill name.
2. Click **Plugins** in the sidebar (or go to claude.ai/plugins), then **Add** > **Upload plugin**. If your sidebar still says Customize, use Customize > Skills > **+** > **+ Create skill** > **Upload a skill**.
3. Toggle each skill on under Customize > Skills.

The upload article names the file `skill.md`; the repo files are `SKILL.md`. Whether the case matters is not confirmed in official docs as of 2026-12-13.

## Troubleshooting

- **"Couldn't connect" or the sign-in window never opens:** confirm the URL ends in `/app/mcp` with no trailing path, and that you are not behind a proxy that blocks claude.ai.
- **Tools missing after approval:** open the connector's "Search and tools" menu and make sure the tools are enabled for the conversation.
- **Asked to sign in again:** approvals expire after 90 days unused, or after you disconnect in Connected Apps. Click **Connect** again.
- **Team or Enterprise member cannot find the connector:** an Owner must add it in Organization settings first.

Sources: [Custom connectors using remote MCP](https://support.claude.com/en/articles/11175166-get-started-with-custom-connectors-using-remote-mcp), [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

Verified 2026-12-15 against (not re-verified on 2026-12-15; last checked 2026-12-13 against the sources listed above)
