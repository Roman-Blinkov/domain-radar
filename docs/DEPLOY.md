# Deploy: Domain Radar product site (Firebase Hosting)

Project `domain-radar-app`. Two hosting sites, both configured in `firebase.json`:

| target | site id | what it serves |
|---|---|---|
| `radar` | `radar-blinkov` (create it) | the real site, custom domain `radar.blinkov.com` |
| `legacy` | `domain-radar-app` (default site, URL https://domain-radar-app.web.app) | only 301 redirects to `https://radar.blinkov.com/<same path>` |

Final URLs: site `https://radar.blinkov.com/`, privacy policy `https://radar.blinkov.com/privacy-policy.html` (this path must never change; set it in Play Console and `WHOIS_PRIVACY_URL`).

## One-time (lead, owner account)

```sh
firebase login
firebase hosting:sites:create radar-blinkov --project domain-radar-app
firebase target:apply hosting radar radar-blinkov --project domain-radar-app     # already in .firebaserc; only if missing
firebase target:apply hosting legacy domain-radar-app --project domain-radar-app # same
```

## Local check

```sh
python3 -m http.server 8080 --directory .   # http://localhost:8080/
firebase emulators:start --only hosting --project domain-radar-app   # applies the real headers
```

## Deploy

Deploy the real site first, attach the domain, verify, and only then deploy the redirect site.
```sh
firebase deploy --only hosting:radar --project domain-radar-app
```
Optional preview: `firebase hosting:channel:deploy preview --only radar --expires 1d`

## Custom domain radar.blinkov.com

1. Firebase console, project domain-radar-app, Hosting, site `radar-blinkov`, Add custom domain, enter `radar.blinkov.com`.
2. The console shows the exact records. Expected: a TXT verification record and an A record (the console lists the IPs; blinkov.com itself already uses Hosting IPs 151.101.1.195 and 151.101.65.195) or a CNAME, for the host `radar`. The owner adds them at the DNS host (Rackspace DNS, stabletransit.com).
3. blinkov.com has no CAA record, so Firebase can issue the certificate. If a CAA record is added later it must allow `letsencrypt.org` and `pki.goog`.
4. Wait for the console to show "Connected" (certificate issuance takes minutes to a few hours). Watch the console status; do not script a polling loop.
5. Verify:
```sh
curl -sI https://radar.blinkov.com/privacy-policy.html | head -20   # 200 + security headers
curl -sI https://radar.blinkov.com/nope | head -3                    # 404
```

## Redirect the old URLs

After step 5 works:
```sh
firebase deploy --only hosting:legacy --project domain-radar-app
curl -sI https://domain-radar-app.web.app/privacy-policy.html | head -5   # 301 to https://radar.blinkov.com/privacy-policy.html
```
GitHub Pages (`roman-blinkov.github.io/domain-radar/`) cannot send HTTP redirects. In the GitHub repo `domain-radar`, replace `index.html` and `privacy-policy.html` with the stubs in `docs/github-pages-stub/` (meta refresh plus a visible link) and push. Keep the stubs forever so old links keep working. Do this only after the Firebase site is live.

## Notes

- Never remove `/privacy-policy.html`. `cleanUrls` is off on purpose.
- HSTS is sent as `max-age=31536000; includeSubDomains` (no preload, since this is a subdomain). Do not submit blinkov.com to hstspreload.org. For a gentle first rollout set `max-age=300` in `firebase.json` and raise it after a day.
- The policy contact address appears twice in `privacy-policy.html` (EN, RU). To change both (macOS sed): `sed -i '' 's/OLD_ADDRESS/NEW_ADDRESS/g' privacy-policy.html`.
- The footer link to the studio points to https://blinkov.com/.
- Rollback: Firebase console, Hosting, Release history.

## Build

`index.html` and `ru/index.html` are generated: edit `tools/build.py` (EN/RU strings live in one dict each), then run `python3 tools/build.py` (needs ImageMagick `magick` only to read image sizes). `privacy-policy.html` and `404.html` are hand-written; the policy wording must not change. Design rationale: `docs/DESIGN.md`.
