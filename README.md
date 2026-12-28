# dimariowray.com

The portfolio and build journal of Dimario Wray, an aspiring software engineer from St. Ann, Jamaica. It documents every project in detail and records the journey from admin work toward software engineering.

## What's on the site

- **Hero**: a glowing hexagon "DW" logo with electric arcs that spins in 3D (first spin about a second after the page opens), over the headline "Building software in public. Every project, documented."
- **About**: the story so far, with a profile card (based in, building now, studying, heading for, GitHub).
- **Projects**: Transcripta, Inventoria, Setwork, LetterForge and this site. Each card has stack tags and openable build notes: why it was built, how it works, where it's at, and what was learned or what's next.
- **Journal**: a dated log of milestones, newest first.
- **Skills**: the admin side and the build side, with tags.
- **GitHub**: a link to the code, with a grid that lights up in a wave when hovered or tapped and follows the pointer.
- **Questions**: short answers that open and close.
- **Contact**: a "Say hi" pop-up that asks one question at a time (topic, optional message, reply email) and sends through Formspree to dimariowray.dev@gmail.com. After sending, it offers "Send another message" and starts fresh.

## Look and motion

A walnut desk with amber ink, matching the LinkedIn banner. A BUILD LOG notebook and gold pen sit on the desk. A fountain pen writes the name in Great Vibes script, tracing each letter's outline, and a glowing ink line follows you down the page at a steady writing pace. Section headings are handwritten in Caveat, body text is Inter, and the code tablet on the desk runs a small interactive demo that links to each project.

Animations always run, even when a device asks for reduced motion. They are kept light so older computers stay smooth: the canvas redraws at 30 frames a second with no glow filters, the rest moves with GPU transforms only, and there is no live background blur. The canvas pauses when the tab is hidden.

## Works on every screen

- The opening screen scales with the window's height as well as its width, so the logo, headline and buttons fit on short laptop screens (for example 1280×600 with Windows scaling at 150%) through to large monitors.
- On phones the section links move into a menu button, tap targets are at least 44px, and skill cards are compact.
- While the contact pop-up is open, the page behind it stays still.

## Editing

The whole site is one hand-written page: no framework and no build tools beyond one Python script.

1. Edit `src/site.html`.
2. Run:

       python3 build.py

   This writes `index.html` (with the favicon filled in) and `vercel.json`.

Never hand-edit `index.html`. The security headers only allow the exact inline script and styles of the latest build, matched by hash, so any change made outside `build.py` will stop the page from loading its styles and script. Inline `style="..."` attributes are not allowed either; the build stops if it finds one.

## Security

`vercel.json` sets a strict Content-Security-Policy and these security headers: X-Frame-Options, X-Content-Type-Options, Referrer-Policy, Permissions-Policy, Cross-Origin-Opener-Policy and Cross-Origin-Resource-Policy. The policy allows only:

- self, Google Fonts and Formspree
- the exact inline script and styles of this build

`.well-known/security.txt` holds the security contact.

## Hosting

Hosted on Vercel from the `main` branch; DNS on Cloudflare. A push to `main` goes live in about a minute.
