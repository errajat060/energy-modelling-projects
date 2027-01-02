# iOS app

The app shows the same pages as the [website](https://errajat060.github.io/energy-modelling-projects/). All pages and figures are inside the app, so the studies work without internet.

## Open it on a Mac

You need [Xcode](https://apps.apple.com/app/xcode/id497799835) 26 or newer and [Node.js](https://nodejs.org/) 22 or newer.

```bash
npm ci
npm run ios
npm run open
```

In Xcode, choose an iPhone simulator at the top and press the play button. For a real iPhone, first choose your Apple account under App > Signing & Capabilities > Team.

## Checked on a Mac from GitHub

Every push to this branch builds the app with Xcode on a Mac from GitHub, starts it in an iPhone simulator and opens six pages. The pictures are in the results of [Build and run the iOS app](https://github.com/errajat060/energy-modelling-projects/actions/workflows/ios-app.yml).

## What the app adds

| Part | What it does |
|---|---|
| `app.js` | Opens other websites in the in-app browser, shares the public address, gives a light tap on buttons and animation steps, and shows a message with "Try again" when there is no internet |
| `app.css` | Keeps the pages below the clock and the notch |
| `offline.html` | Is shown if a page cannot be opened |
| `../scripts/build_app.mjs` | Copies `docs/` to `public/`, fits the links, leaves out PDF files and tracking, and stops if a link leads nowhere |

The CV PDF files open from the website and need internet.
