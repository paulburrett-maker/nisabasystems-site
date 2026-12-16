# nisabasystems.com

The Nisaba Systems website: company pages, app pages, full help guides, FAQs, privacy policies and a support-ticket form. Plain HTML and CSS served by GitHub Pages. No cookies, analytics or third-party requests.

## Editing

- Company pages (home, about, support, contact, privacy, terms): `pages.py`
- Each app's overview, help guide, FAQ and privacy policy: `content/backup.py`, `content/vault.py`
- Emails and the optional form service: settings at the top of `build.py`
- Look and feel: `assets/style.css`

Then run `python3 build.py` and commit everything, including the generated folders.

To add an app: copy `content/vault.py`, change its text and `SLUG`, and add it to `APPS` in `build.py`.

## Pages

| Address | Page |
| --- | --- |
| `/` | Home |
| `/apps/` | All apps |
| `/about/` | Who we are and why |
| `/support/` | Self-help links and the ticket form |
| `/contact/`, `/privacy/`, `/terms/` | Company pages |
| `/backup/`, `/backup/help/`, `/backup/faq/`, `/backup/privacy/` | Nisaba Backup |
| `/vault/`, `/vault/help/`, `/vault/faq/`, `/vault/privacy/` | Nisaba Vault |
| `/rurusafe/…` | Forwards to `/vault/…` (old name) |

Privacy policy addresses for Google Play: `https://nisabasystems.com/backup/privacy/` and `https://nisabasystems.com/vault/privacy/`.

## Support tickets

The form gives each ticket a number like `NS-261216-K7QP` and opens the visitor's email app with everything filled in, addressed to `SUPPORT_EMAIL`. Nothing is sent until they press Send, so no service is needed.

To receive tickets without the email step, create a free form at a service such as Formspree, paste its form address into `FORM_ENDPOINT` in `build.py`, and rebuild. If the service fails, the form falls back to email.

Apps can link straight to a pre-filled form: `/support/?app=Nisaba+Vault&version=1.2.0&device=Pixel+8#ticket`.

## Going live

1. Repo **Settings › Pages**: Source **Deploy from a branch**, branch `main`, folder `/ (root)`.
2. Custom domain `nisabasystems.com` (the `CNAME` file sets it), then tick **Enforce HTTPS** once it's offered.
3. At your DNS provider for nisabasystems.com:
   - `A` records for `@`: `185.199.108.153`, `185.199.109.153`, `185.199.110.153`, `185.199.111.153`
   - `CNAME` for `www`: `paulburrett-maker.github.io`
4. Set up the `support@` and `hello@` mailboxes (or forwards) on the domain.
