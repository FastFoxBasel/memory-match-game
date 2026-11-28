# Memory Match

A small browser memory game built for OOP TA Session #5. Find all eight matching symbol pairs in as few moves as possible. Both the game logic and Python API run in Python; PyScript runs the browser game code through Pyodide.

## Run on the web

Open the following link: https://memory-match-game-ovff-nhp7q5tzu-basel-89e3.vercel.app/

## Run locally

Serve the folder over HTTP (for example, `python -m http.server` from this directory) and open the local address. PyScript loads from its pinned CDN release, so an internet connection is needed. The `/api/health` status indicator works when the project is served through Vercel (or a compatible local Vercel runtime).

## Deploy

1. Create a GitHub repository and push this folder's contents to its `main` branch.
2. Import that repository in Vercel, choose **Other** as the Framework Preset, and keep the project root set to `./`. With no Python framework preset, Vercel serves the root HTML/CSS/Python files statically and maps `api/health.py` to the `/api/health` Python Function.
3. In Vercel → Project Settings → Environment Variables, add `GAME_NAME` with value `Memory Match` for Production and Preview.
4. Redeploy, then open `/api/health` to check the JSON response.
5. Replace the URL below with the deployed address.

Live URL: _add your public `.vercel.app` URL here after deployment._

## Agent workflow

See [`AGENTS.md`](AGENTS.md), [`PIPELINE.md`](PIPELINE.md), and the role files under [`agents/`](agents/).

## Security

No secrets are needed for this project. Keep credentials out of Git and use Vercel's environment settings for deployment configuration.
