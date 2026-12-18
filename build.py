"""Build the live site from src/site.html.

Writes index.html and vercel.json. The Content-Security-Policy only allows the
exact inline <script> and <style> blocks of this build, by SHA-256 hash, so edit
src/site.html and run `python3 build.py`; never hand-edit index.html.
"""
import base64, hashlib, json, re, urllib.parse

src = open('src/site.html', encoding='utf-8').read()
fav = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>👨🏽‍💻</text></svg>"
src = src.replace('{{FAVICON}}', 'data:image/svg+xml,' + urllib.parse.quote(fav, safe="/:='"))
open('index.html', 'w', encoding='utf-8').write(src)

def h(s):
    return "'sha256-" + base64.b64encode(hashlib.sha256(s.encode('utf-8')).digest()).decode() + "'"
scripts = re.findall(r'<script>(.*?)</script>', src, re.S)
styles = re.findall(r'<style>(.*?)</style>', src, re.S)
assert ' style="' not in src.split('<body>')[1], 'inline style attributes are blocked by the CSP'
csp = ("default-src 'self'; script-src 'self' " + ' '.join(map(h, scripts)) +
       "; style-src 'self' " + ' '.join(map(h, styles)) + " https://fonts.googleapis.com"
       "; font-src 'self' https://fonts.gstatic.com; img-src 'self' data:; connect-src 'self' https://formspree.io"
       "; object-src 'none'; base-uri 'none'; form-action 'self' https://formspree.io; frame-ancestors 'none'; upgrade-insecure-requests")
cfg = {"headers": [{"source": "/(.*)", "headers": [
    {"key": "Content-Security-Policy", "value": csp},
    {"key": "X-Frame-Options", "value": "DENY"},
    {"key": "X-Content-Type-Options", "value": "nosniff"},
    {"key": "Referrer-Policy", "value": "strict-origin-when-cross-origin"},
    {"key": "Permissions-Policy", "value": "camera=(), microphone=(), geolocation=(), payment=(), usb=(), magnetometer=(), gyroscope=(), accelerometer=(), browsing-topics=()"},
    {"key": "Cross-Origin-Opener-Policy", "value": "same-origin"},
    {"key": "Cross-Origin-Resource-Policy", "value": "same-origin"}]},
    {"source": "/og-image.png", "headers": [{"key": "Cross-Origin-Resource-Policy", "value": "cross-origin"}, {"key": "Cache-Control", "value": "public, max-age=86400"}]}]}
json.dump(cfg, open('vercel.json', 'w'), indent=2)
print('built index.html; CSP allows %d script and %d style block(s)' % (len(scripts), len(styles)))
