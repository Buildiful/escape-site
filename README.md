# Escape Site by Buildiful®

Solve puzzles and find your way out. Escape Site is a free browser-based game with no account, build step or backend required.

## Play

Open [Escape Site](https://buildiful.github.io/escape-site/). Solve each clue and go to the corresponding page. Game progress stays in the current browser tab. Theme and sound preferences are stored locally. The game is untimed, but records elapsed time for the final result.

## Run locally

From the repository root, run `python3 -m http.server 8000` and open `http://localhost:8000/`. For GitHub Pages, publish the repository root (including `.nojekyll`). All game routes are real static directories. The game is client-side, so its source is inspectable; there is no server-side anti-cheat system.

## Privacy and analytics

See [Privacy](privacy.html) and [Analytics](ANALYTICS.md). The supplied Buildiful Analytics v2.1.0 module is enabled only on the official hostname and follows its regional consent policies. Game functionality does not depend on analytics. Verify production GA4 settings separately before release.

## License

MIT for application source and original game content. Buildiful® trademarks and official brand assets are excluded; see [TRADEMARKS.md](TRADEMARKS.md).
