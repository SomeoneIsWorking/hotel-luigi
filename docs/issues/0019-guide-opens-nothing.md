---
id: 0019
title: The pause menu's Guide opens nothing
status: open
symptom: Choosing Guide in the pause menu (and in the ScareScraper menu) returns to the menu with nothing shown.
state_items: [S019]
tags: [menus]
created: 2026-12-22
updated: 2026-12-22
---

# The pause menu's Guide opens nothing

The guide is a web document the Switch shows in its offline browser. The fork answers that call as "window closed" at once
(`games/lm3/runtime/lm3_imports.c`: `web_ShowOfflineHtmlPage`), so the menu entry is dead.

Seen 2026-12-22: the entry spins briefly and the menu comes back; the log names the guide's page in the game's own files
(`html/EUen/index.html`).
