# Relay Bloom / booth guide

Open index.html in an up-to-date browser next to course.js. No dependencies, network or installation for play. Use Space or Start. Tap F for a circle or J for a diamond as it reaches a white ring. Either on-screen pad also works. One person may play both pads, or two visitors can share. Esc resets the active round. Start cycles through four charts. The session record is in memory; reload to clear it. Return from a hidden tab resets the round rather than letting it continue unattended.

One perfect catch (±85 ms) earns 100 points; a catch inside ±210 ms earns 50. Add twice the current streak, capped at 20. A missed note breaks the streak. A stray input costs 25 points without going below zero. A 115 ms debounce avoids key chatter. Sounds are synthesized with Web Audio; play also works muted. The reduced-motion preference disables decorative rotation and after-rings.

## Rebuild and inspect

Use Python 3.12 for the exact release, or a recent Python 3. In the project directory run:

    python charts.py 27
    python -m unittest -v test_charts.py

The release gate writes course.js for seeds 27 to 30. For an alternate four-course pack, run charts.py with another integer seed after the tests. Python's sampling implementation can vary across versions. The front end only loads index.html and course.js; publish those two files to static hosting for the playable URL. Publish source, README and license to a separate public repository when approved.

## JetBrains build

The release was generated with the unittest build runner from the Python plugin bundled in JetBrains PyCharm Community Edition 2024.1.7, invoked locally on Linux without an account. Reproduce in that PyCharm installation by running the test file as a Python unittest target with this directory as its working directory, or from a terminal:

    python "$PYCHARM_HOME/plugins/python-ce/helpers/pycharm/_jb_unittest_runner.py" --path test_charts.py

The final test writes course.js. Only use a build with a green suite. The runner is upstream tooling and is not redistributed. BUILD_RECEIPT.txt includes the version and a path-redacted test transcript. No graphical IDE session is claimed. A separate formatter attempting a local socket failed in this environment and was not used to generate this release.

## Verification boundaries

The video is an actual local browser recording with timed, programmatically triggered controls, no injected score. It exercises the result view and next course. See VERIFICATION.txt. The touch test simulates a phone viewport; it is not a physical-device or booth test.
