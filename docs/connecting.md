# Connecting and Signing In

## What Happens

1. You add `https://empoweredinvestormarketplace.com/app/mcp` to your AI app.
2. The app finds EIM's sign-in server on its own (OAuth discovery) and registers itself (Dynamic Client Registration, or a Client ID Metadata Document for apps that publish one). You never paste keys or client IDs.
3. A browser opens the EIM **Connect** page. It shows the app's name, where it returns to, and what it will be able to do:
   - **Search listings and read pro formas** (`listings:read`)
   - **See your hot sheets** (`hotsheets:read`)
   - **Create and update hot sheets** (`hotsheets:write`)
4. If you are signed out, choose **Create Free Account** (free investor account) or **Log In** (password or one-time code). New accounts confirm their email first; you can confirm on another device and the Connect page continues on its own.
5. Click **Approve**. The browser returns to your app, which is now connected. EIM emails you when a new app connects.

Apps that registered themselves show an **Unverified App** label: only continue if you just started connecting it. Apps that return to your own computer (Claude Code, Codex, Cursor and other desktop tools) must be approved in a browser on that same computer.

## Staying Signed In

Access tokens last one hour and renew automatically. You approve again only if the app goes unused for 90 days, or after you disconnect it, reset your password, or EIM disables the connection.

## Disconnecting

Go to [Account → Connected Apps](https://empoweredinvestormarketplace.com/app/account/connected-apps) and choose **Disconnect**. The app's next request is refused.

## Any Account Type

Agents and admins can connect too, but the connector only ever offers investor tools on their account.
