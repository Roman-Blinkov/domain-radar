# Deploy: Domain Radar product site (nginx on host `milan`)

Firebase Hosting is not used any more. Since 11 Dec 2026 the site `https://radar.blinkov.com/` is served by nginx on host `milan` from `/opt/sites/radar`. The files `firebase.json` and `.firebaserc` are history; do not run `firebase deploy`.

The privacy policy URL `https://radar.blinkov.com/privacy-policy.html` must never change (it is set in Play Console and `WHOIS_PRIVACY_URL`).

## Deploy

Run from the repo root.

```sh
# 1. build (the app is live on Google Play)
python3 tools/build.py --play-live

# 2. backup of what is served now
ssh milan 'cp -a /opt/sites/radar /opt/sites/radar.bak-$(date -u +%Y%m%d%H%M%S)'

# 3. publish only the site files
rsync -a --delete --exclude .DS_Store \
  index.html 404.html privacy-policy.html download.html terms.html robots.txt sitemap.xml llms.txt style.css \
  ru brand fonts img \
  milan:/opt/sites/radar/

# 4. permissions
ssh milan 'chmod -R a+rX /opt/sites/radar'
```

Note: `download/` (the APK and its `.sha256`, see `docs/PUBLISHING.md` in the app repository) is uploaded separately and is not part of this rsync, so it survives a deploy. `--delete` applies inside the sent directories (`ru`, `brand`, `fonts`, `img`). A stale top-level file has to be removed on `milan` by hand.

## What is published

Published: `index.html`, `ru/`, `brand/`, `privacy-policy.html`, `404.html`, `robots.txt`, `sitemap.xml`, `llms.txt`, `style.css`, `fonts/`, `img/`.

Not published (the list that used to be the `firebase.json` ignore list, plus the maintenance page): `docs/`, `tools/`, `assets-src/`, `redirect/`, `maintenance/`, `firebase.json`, `.firebaserc`, `README.md`, every dotfile and dot directory.

## Headers

Firebase used to send the security and cache headers from `firebase.json`. nginx on `milan` must send the same (its config is outside this repo): the strict CSP (exact value in `firebase.json`, first `Content-Security-Policy` entry: `default-src 'none'; script-src 'none'; style-src 'self'; img-src 'self' data:; font-src 'self'; ...`), HSTS, `X-Content-Type-Options`, `Referrer-Policy`, long immutable cache for `fonts/` and `img/`, and `style.css?v=<hash>` busting. The site has no inline styles and no scripts, so the CSP must stay that strict.

## Check after deploy

```sh
curl -sI https://radar.blinkov.com/ | head -20
curl -sI https://radar.blinkov.com/brand/ | head -5
curl -s https://radar.blinkov.com/privacy-policy.html | head -5
```

Rollback: `ssh milan 'rsync -a --delete /opt/sites/radar.bak-<stamp>/ /opt/sites/radar/'`.

## Access
Since 14 December 2026 radar.blinkov.com is open to everyone in HAProxy on milan (`/opt/headscale/haproxy/haproxy.cfg`; the earlier `radar_public` path list is no longer enforced). The maintenance switch is `~/Projects/oracle/scripts/site-maintenance.sh on|off radar` (`docs/MAINTENANCE.md`); while it is on, the public gets the 503 page instead of the site, including the privacy policy that Google Play checks.
