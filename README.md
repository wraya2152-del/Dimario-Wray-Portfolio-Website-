# dimariowray.com

Dimario Wray's portfolio: a dark, electric-blue single page (moving perspective grid, glowing 3D "DW" logo, glass cards) covering skills, projects, path and FAQ, with a one-question-at-a-time contact pop-up that sends through Formspree.

## Editing

Edit `src/site.html`, then run:

    python3 build.py

That writes `index.html` and `vercel.json`. The security headers only allow the exact inline script and styles of the latest build (by hash), so never hand-edit `index.html`.

Hosted on Vercel; DNS on Cloudflare. `.well-known/security.txt` holds the security contact.
