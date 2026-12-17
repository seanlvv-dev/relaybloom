# Relay Bloom

**Category 3 · Event Mini Game**

Two visitors step up to one screen, take one key each and try to grow a flower together before the next pair gets its turn.

## Why this belongs at a booth

The usual kiosk has one player, a line of spectators and a setup menu in between. Relay Bloom turns the bystander into a teammate. One person tracks the green circles, one follows the coral diamonds. A perfect catch grows a full petal, a near catch leaves a smaller one, and a miss leaves a gap. The flower is a picture of the round: each section shows not only whether a note landed but which side contributed. One player can also try both pads.

## How it works

A Python compiler samples 128 legal charts per seed, rejects any sequence with three hits in a row on one side and selects a balanced path. Each side receives exactly five touches in each half. Pulse gaps shrink in four steps from 1,090 to 740 ms. Visible shape, physical side and color all carry the same instruction. The scoring windows do not overlap. The game compares each input against elapsed time rather than counting rendered frames. A stray press costs 25 points and breaks the chain. Empty space between notes is part of the challenge.

The booth needs a browser, two keys or the built-in touch pads, and no server. No names, sign-ups, camera frames or remote scores are collected. After 20 seconds the screen shows the breakdown. The next pair can start immediately or let the booth return to the attract screen after 14 seconds. Refresh clears the local session record.

## Tooling and test method

The headless build used the Python test runner bundled in JetBrains PyCharm Community 2024.1.7. It compiled the four seeded play schedules and exercised six checks for fairness, replay, spacing, output and integration. The tooling receipt and reproducible build instructions are in the project. No JetBrains AI account, GRID data or external game assets were used. The included muted video is an automated keyboard playthrough in Chromium, not a staged claim of a public event or user study.

## Disclosure and next test

This implementation, its chart logic, visual composition, test code and submission draft were produced with substantial generative AI assistance. No in-game AI service is needed. The next experiment is to compare first-time hit rates across touchscreens and keyboards under realistic booth noise and display latency. No physical booth tests have been claimed.
