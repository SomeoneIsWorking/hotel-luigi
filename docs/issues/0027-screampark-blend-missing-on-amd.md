---
id: 0027
title: ScreamPark's player page is drawn wrong, or stops the game, on AMD
status: resolved
symptom: a black square with white blobs covers the first player figures on ScreamPark's page for the number of players; started without the launcher, the game stops there
state_items: [S023]
tags: [vulkan, screampark, blend]
created: 2026-12-23
updated: 2026-12-23
---

Found 2026-12-23 on the Ally while looking for the texts of 0026. Press ScreamPark, then Confirm on a game.

Cause: `nvn_vk_draw.c:exec` (`OP_BLEND`) knew only OVERLAY of the console's advanced blend equations on a GPU without
`VK_EXT_blend_operation_advanced`, which AMD's driver lacks. The glow on the chosen players uses SCREEN (mode 22), so it was drawn without blending
(the launcher's `HL_VK_MISSING=warn`) or ended the game.

Fix (fork `fb44d89`): SCREEN is src + (1 - src) * dst with the source times its alpha, which the fixed functions draw exactly once the fragment stage
has multiplied (`MX_FO_ADV_SCREEN`). Shown on the Ally with two to six players. `tests/mx_loop_guard_test.c` checks the stage's text.

An equation other than SCREEN and OVERLAY is still missing on such a GPU; the log now names its number.
