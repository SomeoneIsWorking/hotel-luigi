---
id: 0022
title: Send improvements upstream to Hotel Luigi
status: in-progress
created: 2026-12-22
---

# Send improvements upstream to Hotel Luigi

Decided by the user on 2026-12-22 (relayed by the Fedora coordinator): improvements made in the fork are offered to
`Zexyen/Hotel-Luigi` as pull requests. The coordinator counted 9 of the last 10 from outsiders merged, from two people.

## Design

- Upstream's contribution rules are read first (none are written down; its `docs/TESTING.md` says what to run).
- Each pull request is one self-contained fix or feature other players would want, on upstream's current main, with captures
  from the running game. Candidate for the first: Xbox button pictures as an option.
  Its art is in the fork (`games/lm3/runtime/art/`).
- The text is the user's ("I", "my fork") and follows the workspace rules for pull requests.
- One at a time: the first is sent and its link reported; no further one goes out until upstream has answered it.

## Progress

- 2026-12-23: the first is open, [#243](https://github.com/Zexyen/Hotel-Luigi/pull/243): the coloured Xbox buttons as a setting, `xbox_buttons`,
  off by default. Branch `xbox-button-colours` of the fork (`a64430e`, on their `047031c`); pictures in the fork's
  prerelease `pr-243-media`. Checked in the running game on Fedora, with their self-tests; not on Windows or macOS.
- Left out of it: the controller drawings and the Controls page's lines, which also need a change to a game function. They are a
  later pull request, if this one is wanted.
- Waiting for upstream's answer. When the fork next merges upstream, `xbox_buttons` meets the fork's own version, which has no plain
  Xbox look.

## Done when

The first pull request is answered, and the next steps are decided from that answer.
