---
id: 0023
title: The pad self-test fails now and then on a busy computer
status: open
symptom: "mouse down: right stick down" fails in about one run of 14 with the load near 18
state_items: []
tags: [test, input]
created: 2026-12-23
updated: 2026-12-23
---

# The pad self-test fails now and then on a busy computer

Seen on Fedora: 2 failures in 27 runs; the one that was caught is the mouse check. `runtime/nnpad_sdl.c:nnpad_selftest` sleeps
20 ms, moves the mouse 6 counts and expects a push of about a quarter. The stick's value is counts over the time that really
passed, so a longer sleep gives a smaller push. That is read from the code; the times were not measured.

Fix: the test compares with the time it measured instead of 20 ms. The game is not affected.
