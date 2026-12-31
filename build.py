"""Build the live site from src/site.html.

Writes index.html, links.html (served at /links), sandbox-worker.js and vercel.json. The Content-Security-Policy only allows the
exact inline <script> and <style> blocks of this build, by SHA-256 hash, so edit
src/site.html and run `python3 build.py`; never hand-edit index.html.
"""
import base64, hashlib, json, re, urllib.parse

fav = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>👨🏽‍💻</text></svg>"
pages = {'src/site.html': 'index.html', 'src/links.html': 'links.html'}
built = []
for a, b in pages.items():
    page = open(a, encoding='utf-8').read().replace('{{FAVICON}}', 'data:image/svg+xml,' + urllib.parse.quote(fav, safe="/:='"))
    assert ' style="' not in page.split('<body>')[1], 'inline style attributes are blocked by the CSP (%s)' % a
    open(b, 'w', encoding='utf-8').write(page)
    built.append(page)
src = '\n'.join(built)

def h(s):
    return "'sha256-" + base64.b64encode(hashlib.sha256(s.encode('utf-8')).digest()).decode() + "'"
scripts = re.findall(r'<script>(.*?)</script>', src, re.S)
styles = re.findall(r'<style>(.*?)</style>', src, re.S)
csp = ("default-src 'self'; script-src 'self' " + ' '.join(map(h, scripts)) +
       "; style-src 'self' " + ' '.join(map(h, styles)) + " https://fonts.googleapis.com"
       "; font-src 'self' https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self' https://formspree.io"
       "; object-src 'none'; base-uri 'none'; form-action 'self' https://formspree.io; frame-ancestors 'none'; upgrade-insecure-requests")
open('sandbox-worker.js', 'w', encoding='utf-8').write(open('src/sandbox-worker.js', encoding='utf-8').read())
# the terminal's code runner gets its own, separate policy: it may evaluate typed JavaScript,
# but loads nothing and can't reach the network. The pages themselves never allow eval.
WORKER_CSP = "default-src 'none'; script-src 'unsafe-eval'"
cfg = {"cleanUrls": True, "headers": [{"source": "/((?!sandbox-worker\\.js).*)", "headers": [
    {"key": "Content-Security-Policy", "value": csp},
    {"key": "X-Frame-Options", "value": "DENY"},
    {"key": "X-Content-Type-Options", "value": "nosniff"},
    {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
    {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(), payment=(), usb=(), magnetometer=(), gyroscope=(), accelerometer=(), browsing-topics=()"},
    {"key": "Cross-Origin-Opener-Policy", "value": "same-origin"},
    {"key": "Cross-Origin-Resource-Policy", "value": "same-origin"}]},
    {"source": "/sandbox-worker.js", "headers": [{"key": "Content-Security-Policy", "value": WORKER_CSP}, {"key": "X-Content-Type-Options", "value": "nosniff"},
        {"key": "Cross-Origin-Resource-Policy", "value": "same-origin"}, {"key": "Cache-Control", "value": "no-cache"}]},
    {"source": "/og-image.png", "headers": [{"key": "Cross-Origin-Resource-Policy", "value": "cross-origin"}, {"key": "Cache-Control", "value": "public, max-age=86400"}]}]}
json.dump(cfg, open('vercel.json', 'w'), indent=2)
print('built index.html + links.html; CSP allows %d script and %d style block(s)' % (len(scripts), len(styles)))
