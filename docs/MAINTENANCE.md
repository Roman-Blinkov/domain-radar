# Maintenance page: radar.blinkov.com

[maintenance/index.html](../maintenance/index.html) is the "Back shortly / Скоро вернёмся" page in the design of this
site. While radar.blinkov.com is closed for work, HAProxy on milan answers with it and HTTP **503** (`Retry-After: 600`)
instead of the site.

The switch lives in the repository `oracle` (it runs the HAProxy on milan for both blinkov.com and radar.blinkov.com):
full description in `~/Projects/oracle/docs/MAINTENANCE.md`.

```bash
cd ~/Projects/oracle
./scripts/site-maintenance.sh on radar         # radar.blinkov.com: the page, 503
./scripts/site-maintenance.sh status
./scripts/site-maintenance.sh on --all radar # the page for Tailscale too
./scripts/site-maintenance.sh off radar        # the site again
```

With plain `on`, Tailscale keeps seeing the real site, so you can check your work; to see the page from Tailscale:
`curl -H 'X-Maintenance-Preview: 1' https://radar.blinkov.com/`. With `on --all`, Tailscale gets the page too; to see the real
site: `curl -H 'X-Maintenance-Bypass: 1' https://radar.blinkov.com/`. Each switch takes up to 15 seconds (HAProxy reload).

## Editing the page

- One self-contained file: styles inside, no scripts, no fonts or images from the network. The tokens copy
  `docs/BRAND.md` (v3.1: Paper and Lilac, Night by the system setting, one Leaf accent, the countdown-ring mark).
- Keep it under 12 KB: HAProxy on milan returns the whole file from one 16 KB buffer.
- The copy says the app is not affected: the list and reminders live on the phone. Keep that true.
- Look at it locally: open the file in a browser.
- Put the new version on milan: `cd ~/Projects/oracle && ./scripts/site-maintenance.sh pages` (copies the file, checks
  the config and reloads HAProxy if the rules are installed).

State on 12 December 2026: the page is on milan (`/opt/headscale/haproxy/acl/maintenance/radar.html`) and the
rules are in the live `haproxy.cfg` (`install` was run). Both maps are empty, so the site is served as usual.
