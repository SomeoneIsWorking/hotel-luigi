---
id: 0019
title: The pause menu's Guide opens nothing
status: resolved
symptom: Choosing Guide in the pause menu (and in the ScareScraper menu) returns to the menu with nothing shown.
state_items: [S019]
tags: [menus]
created: 2026-12-22
updated: 2026-12-23
---

# The pause menu's Guide opens nothing

The guide is a web document the Switch shows in its offline browser. The fork answers that call as "window closed" at once
(`games/lm3/runtime/lm3_imports.c`: `web_ShowOfflineHtmlPage`), so the menu entry is dead.

Seen 2026-12-22: the entry spins briefly and the menu comes back; the log names the guide's page in the game's own files
(`html/EUen/index.html`).

Cause: `web_ShowOfflineHtmlPage` had no browser and no pages: setup did not unpack them.

Fix: setup unpacks the pages from the player's package and the port shows them itself, with the buttons in use
([game-menus](../game-menus.md#the-guide)). An install from before gets them on its next setup run; without them the entry says so.

Seen 2026-12-23 on the Ally (hidden copy), Xbox buttons: every page opened from the pause menu, and the menu came back after it.
