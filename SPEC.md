# Memory Match specification

Build a responsive browser memory game with 8 symbol pairs, a move counter, matched-pair counter, mismatch reveal delay, and restart control. Implement the game rules and page interaction in Python running in the browser with PyScript. The browser calls a Python `/api/health` route. The route reads `GAME_NAME` from the deployment environment and returns JSON. Game rules belong in testable classes. Do not store secrets in the repository.
