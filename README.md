# Memory Match

A small browser memory game built for OOP TA Session #5. Find all eight matching symbol pairs in as few moves as possible.

## Run locally

Open `index.html` in a browser to play. The `/api/health` status indicator works when the project is served through Vercel (or a compatible local Vercel runtime).

## Deploy

1. Create a GitHub repository and push this folder's contents to its `main` branch.
2. Import that repository in Vercel; the included `vercel.json` configures the Python function.
3. In Vercel → Project Settings → Environment Variables, add `GAME_NAME` with value `Memory Match` for Production and Preview.
4. Redeploy, then open `/api/health` to check the JSON response.
5. Replace the URL below with the deployed address.

Live URL: _add your public `.vercel.app` URL here after deployment._

## Agent workflow

See [`AGENTS.md`](AGENTS.md), [`PIPELINE.md`](PIPELINE.md), and the role files under [`agents/`](agents/).

## Security

No secrets are needed for this project. Keep credentials out of Git and use Vercel's environment settings for deployment configuration.
