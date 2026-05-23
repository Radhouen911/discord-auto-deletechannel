Discord Bot — Handy Utilities

Overview

This small repo contains a couple of lightweight Python utilities for working with a Discord server. They're intentionally simple and easy to inspect — think of them as personal scripts you can run, tweak, and then stash in a toolbox.

What's here

- `delete-channels.py` — a tiny script that lists (and optionally deletes) text channels whose names match a condition.

Why this exists

Sometimes you create a bunch of temporary channels (for events, playtests, or cleanup) and want a quick way to remove the ones you no longer need. `delete-channels.py` helps with that.

Requirements

- Python 3.10+ recommended
- `discord.py` library (v2.x)

Quick install

```powershell
pip install discord.py
```

Or with a `requirements.txt`

Configuration

This script reads two environment variables:

- `GUILD_ID` — the numeric ID of the Discord guild (server) to operate on.
- `APP_TOKEN` — your bot token.

Usage

`delete-channels.py` currently prints names of matching channels. To actually delete channels, uncomment or replace the `print(i.name)` line with `await i.delete()` (and be careful — deletion is permanent).

Example flow

1. Update the condition inside the script (it currently checks if `"closed-" in i.name`) for example leftover channels from the ticket tools
2. Set `GUILD_ID` and `APP_TOKEN` environment variables.
3. Run the script.

- The script uses `discord.Intents.default()` and enables `message_content` — depending on bot permissions and API changes you may need to adjust intents and bot privileges in the Discord developer portal.

License

Use this code however you like — add a license file if you plan to share it publicly.
Thanks
