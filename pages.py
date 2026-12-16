"""Text for the company pages: home, apps, about, support, contact, privacy and terms.

Each page is HTML inside a Python string. Edit the words freely; keep the tags balanced.
"""


def app_cards(apps, show_status=True):
    cards = ""
    for a in apps:
        status = f'<span class="badge">{a.STATUS}</span>' if show_status else ""
        cards += f"""<article class="card app-card">
<div class="icon" aria-hidden="true">{a.ICON}</div>
<h3>{a.NAME}</h3>{status}
<p class="muted">{a.SUMMARY}</p>
<div class="links"><a href="/{a.SLUG}/">Overview</a><a href="/{a.SLUG}/help/">Help guide</a><a href="/{a.SLUG}/privacy/">Privacy</a></div>
</article>"""
    return f'<div class="grid">{cards}</div>'


VALUES = """<div class="grid values">
<div class="card"><h3>Your things stay yours</h3><p>Files go from your phone to storage you choose, or stay on the phone. We have no servers holding your data, so there's nothing of yours for us to lose, sell or hand over.</p></div>
<div class="card"><h3>No ads, no tracking</h3><p>No advertising, no analytics and no accounts with us. You pay once for the extras, and that's the whole business model.</p></div>
<div class="card"><h3>Locked with your key</h3><p>Where encryption is offered it happens on your phone, with a password or a key only your phone holds. We can't open it, and nor can anyone else.</p></div>
<div class="card"><h3>Plain language</h3><p>Every app has a full help guide and a privacy policy you can actually read in a few minutes.</p></div>
</div>"""


def home(ctx):
    body = f"""<div class="wrap">
<section class="hero">
<p class="eyebrow">Private apps for Android</p>
<h1>Keep what matters. Keep it to yourself.</h1>
<p class="lead">{ctx['COMPANY']} makes simple, ad-free Android apps that look after your photos, messages and files, without sending them to us.</p>
<div class="btns"><a class="btn" href="/apps/">See the apps</a><a class="btn ghost" href="/support/">Get help</a></div>
</section>
<h2>Our apps</h2>
{app_cards(ctx['APPS'])}
<h2>How we build them</h2>
{VALUES}
<h2>Need a hand?</h2>
<p>Each app has a full <strong>help guide</strong> and answers to common questions. If that doesn't sort it, <a href="/support/#ticket">raise a support ticket</a> and a real person will reply by email.</p>
</div>"""
    return "/", ctx["COMPANY"], "Private, ad-free Android apps: Nisaba Backup and Nisaba Vault.", body, None


def apps(ctx):
    rows = "".join(
        f"<tr><th><a href=\"/{a.SLUG}/\">{a.NAME}</a></th><td>{a.SUMMARY}</td><td>{a.PRICE}</td><td>{a.STATUS}</td></tr>"
        for a in ctx["APPS"]
    )
    body = f"""<div class="wrap">
<p class="eyebrow">Apps</p>
<h1>Our apps</h1>
<p class="lead">Two apps so far, both for Android, both built the same way: no ads, no tracking, and your data never passes through us.</p>
{app_cards(ctx['APPS'])}
<h2>At a glance</h2>
<div class="table-scroll"><table class="plain"><thead><tr><th>App</th><th>What it does</th><th>Price</th><th>Status</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="muted small">iPhone versions aren't available yet.</p>
</div>"""
    return "/apps/", "Apps", "Nisaba Systems apps for Android.", body, "/apps/"


def about(ctx):
    body = f"""<div class="wrap narrow">
<p class="eyebrow">About</p>
<h1>Who we are</h1>
<p class="lead">{ctx['COMPANY']} is a small, independent app maker. We build the apps we wanted for our own family and couldn't find: ones that work quietly, cost little, and respect the people using them.</p>

<h2>Why we're doing this</h2>
<p>Too many everyday apps are paid for with your attention and your data. Free apps fill the screen with adverts, quietly report what you do, and keep your files on servers you don't control. Backups are squeezed into whatever free cloud space you happen to have, and private photos sit in galleries anyone holding your phone can scroll through.</p>
<p>We think it should be simpler than that:</p>
<ul class="ticks">
<li>Your photos, messages and files belong to you, and should live on your phone or in storage you choose.</li>
<li>An app should do one job well, and tell you plainly what it does with your information.</li>
<li>If an app is worth having, a fair one-off price beats a lifetime of adverts.</li>
</ul>
<p>So that's how we build. Our apps have no servers of their own holding your data, no analytics and no adverts. Where something is encrypted, it's locked on your phone with a key only you or your phone hold.</p>

<h2>Where the name comes from</h2>
<p>Nisaba was the Sumerian goddess of writing and record-keeping, the patron of scribes who kept the first written records safe. Keeping people's records safe is what our apps are for.</p>

<h2>How we're funded</h2>
<p>By the people who use our apps, through one-off purchases on Google Play. We don't sell data, run adverts or take money to put anything in front of you.</p>

<h2>Get in touch</h2>
<p>Questions, ideas or problems: <a href="/contact/">contact us</a> or <a href="/support/#ticket">raise a support ticket</a>.</p>
</div>"""
    return "/about/", "About us", "Who Nisaba Systems is and why we build private, ad-free apps.", body, "/about/"


def support(ctx):
    app_opts = "".join(f"<option>{a.NAME}</option>" for a in ctx["APPS"])
    self_help = "".join(
        f'<div class="card"><h3>{a.ICON} {a.NAME}</h3><ul><li><a href="/{a.SLUG}/help/">Help guide</a></li>'
        f'<li><a href="/{a.SLUG}/faq/">Questions and answers</a></li><li><a href="/{a.SLUG}/privacy/">Privacy policy</a></li></ul></div>'
        for a in ctx["APPS"]
    )
    body = f"""<div class="wrap narrow">
<p class="eyebrow">Support</p>
<h1>How can we help?</h1>
<p class="lead">Most answers are in the help guides. If yours isn't, raise a ticket below and we'll reply by email.</p>

<h2>Start here</h2>
<div class="grid">{self_help}</div>

<h2 id="ticket">Raise a support ticket</h2>
<p>Tell us what happened and we'll get back to you by email. You'll get a ticket number to quote if you need to follow up.</p>
<div class="callout small"><strong>Please don't send passwords, backup passwords or recovery codes.</strong> We will never ask for them, and we can't open your backups or vault anyway.</div>

<form id="ticket-form" class="ticket" data-email="{ctx['SUPPORT_EMAIL']}" data-endpoint="{ctx['FORM_ENDPOINT']}" novalidate>
<div class="row2">
<div><label for="t-name">Your name</label><input id="t-name" name="name" autocomplete="name" required></div>
<div><label for="t-email">Email for our reply</label><input id="t-email" name="email" type="email" autocomplete="email" required></div>
</div>
<div class="row2">
<div><label for="t-app">App</label><select id="t-app" name="app" required>{app_opts}<option>Something else</option></select></div>
<div><label for="t-type">What is it about?</label><select id="t-type" name="type" required>
<option>Something isn't working</option><option>How do I…?</option><option>Idea or suggestion</option><option>Purchase or refund</option><option>Privacy request</option><option>Other</option></select></div>
</div>
<div class="row2">
<div><label for="t-version">App version <span class="hint">(Settings, at the bottom)</span></label><input id="t-version" name="version" placeholder="e.g. 1.0.3"></div>
<div><label for="t-device">Phone and Android version</label><input id="t-device" name="device" placeholder="e.g. Samsung A54, Android 15"></div>
</div>
<div><label for="t-subject">Subject</label><input id="t-subject" name="subject" maxlength="120" required></div>
<div><label for="t-details">What happened? <span class="hint">What you did, what you expected, and what happened instead</span></label><textarea id="t-details" name="details" required></textarea></div>
<div><label for="t-log">Problem report <span class="hint">(optional: in Nisaba Vault, ⋮ → Report a problem → copy, then paste here)</span></label><textarea id="t-log" name="log" style="min-height:90px"></textarea></div>
<label class="check"><input type="checkbox" name="consent" required> I'm happy for {ctx['COMPANY']} to use these details to answer this ticket.</label>
<div><button class="btn" type="submit">Create ticket</button></div>
</form>

<div id="ticket-result" class="result card" aria-live="polite">
<p class="muted" style="margin:0">Your ticket number</p>
<p class="ref" id="ticket-ref"></p>
<div id="sent-online"><p>Thanks, your ticket has been sent. We'll reply to the email address you gave.</p></div>
<div id="sent-email"><p><strong>One more step:</strong> your email app should have opened with the ticket filled in. Press <strong>Send</strong> there to raise it.</p>
<p>If nothing opened, copy the ticket below and email it to <a href="mailto:{ctx['SUPPORT_EMAIL']}">{ctx['SUPPORT_EMAIL']}</a>.</p></div>
<pre class="copy" id="ticket-copy"></pre>
<button class="btn ghost" type="button" id="copy-ticket">Copy ticket</button>
</div>

<h2>What happens next</h2>
<ul>
<li>We read every ticket ourselves and reply by email, usually within a few working days.</li>
<li>Reply to our email to add anything; keep the ticket number in the subject.</li>
<li><strong>Purchases and refunds:</strong> apps are bought through Google Play, so refunds go through Google Play first. See <a href="https://support.google.com/googleplay/answer/2479637" rel="noopener">Google Play's refund help</a>. If that doesn't work, raise a ticket and we'll help.</li>
<li><strong>Privacy requests:</strong> our apps don't send us your data, so the only information we hold about you is what you send us in support emails. Ask and we'll delete it.</li>
</ul>
</div>"""
    return "/support/", "Support", "Help guides, answers and support tickets for Nisaba Systems apps.", body, "/support/"


def contact(ctx):
    body = f"""<div class="wrap narrow">
<p class="eyebrow">Contact</p>
<h1>Contact us</h1>
<p class="lead">We're a small team and we read everything.</p>
<div class="grid">
<div class="card"><h3>Help with an app</h3><p>Please <a href="/support/#ticket">raise a support ticket</a> so nothing gets lost, or email <a href="mailto:{ctx['SUPPORT_EMAIL']}">{ctx['SUPPORT_EMAIL']}</a>.</p></div>
<div class="card"><h3>Everything else</h3><p>Press, partnerships, ideas or a friendly hello: <a href="mailto:{ctx['CONTACT_EMAIL']}">{ctx['CONTACT_EMAIL']}</a>.</p></div>
</div>
<h2>Developer details</h2>
<table class="plain">
<tr><th>Developer name</th><td>{ctx['COMPANY']}</td></tr>
<tr><th>Website</th><td>nisabasystems.com</td></tr>
<tr><th>Support email</th><td><a href="mailto:{ctx['SUPPORT_EMAIL']}">{ctx['SUPPORT_EMAIL']}</a></td></tr>
</table>
</div>"""
    return "/contact/", "Contact", "How to contact Nisaba Systems.", body, "/contact/"


def privacy(ctx):
    links = "".join(f'<li><a href="/{a.SLUG}/privacy/">{a.NAME} privacy policy</a></li>' for a in ctx["APPS"])
    form_line = (
        "<p>Support tickets are sent through a form service, which passes them on to our mailbox under its own privacy policy.</p>"
        if ctx["FORM_ENDPOINT"] else
        "<p>The support form doesn't send anything by itself: it fills in an email in your own email app, and you choose whether to send it.</p>"
    )
    body = f"""<div class="wrap narrow policy">
<p class="eyebrow">Privacy</p>
<h1>Privacy</h1>
<p class="lead">This page covers this website and support. Each app has its own policy:</p>
<ul>{links}</ul>
<h2>This website</h2>
<p>No cookies, no analytics, no adverts and no tracking scripts. Pages load nothing from other websites. The site is hosted by GitHub Pages, which, like any web host, records visitors' internet addresses in its own logs for security. See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener">GitHub's privacy statement</a>.</p>
<h2>Support emails</h2>
{form_line}
<p>When you email us we keep your message, your email address and anything you include, only to answer you and to improve the apps. We don't share it, sell it or add you to a mailing list. Ask us any time to delete it.</p>
<h2>Contact</h2>
<p><a href="mailto:{ctx['SUPPORT_EMAIL']}">{ctx['SUPPORT_EMAIL']}</a></p>
</div>"""
    return "/privacy/", "Privacy", "How nisabasystems.com and Nisaba Systems support handle your information.", body, "/privacy/"


def terms(ctx):
    body = f"""<div class="wrap narrow policy">
<p class="eyebrow">Terms</p>
<h1>Terms of use</h1>
<p class="lead">The short version: use the apps for your own lawful purposes, keep your own passwords safe, and keep more than one copy of anything irreplaceable.</p>
<h2>Using our apps</h2>
<p>Our apps are licensed to you through Google Play, and Google Play's terms apply to downloads and purchases. You may use them for personal, lawful purposes.</p>
<h2>Your data and passwords</h2>
<p>Your files stay on your phone or in storage you choose. Where you set a password for encryption, only you know it. We can't recover a forgotten password or open an encrypted backup or vault for you.</p>
<h2>No guarantee</h2>
<p>We work hard to make the apps reliable, but phones, storage services and networks can fail. The apps are provided as they are, and to the extent the law allows, we aren't liable for lost data or other losses from using them. Nothing here takes away rights you have under consumer law.</p>
<h2>Changes</h2>
<p>If these terms change, the new version will be here with a new date.</p>
<h2>Contact</h2>
<p><a href="mailto:{ctx['SUPPORT_EMAIL']}">{ctx['SUPPORT_EMAIL']}</a></p>
</div>"""
    return "/terms/", "Terms", "Terms of use for Nisaba Systems apps and website.", body, "/terms/"


def not_found():
    return """<div class="wrap narrow"><h1>Page not found</h1>
<p class="lead">That page doesn't exist, or it has moved.</p>
<div class="btns"><a class="btn" href="/">Home</a><a class="btn ghost" href="/support/">Support</a></div></div>"""


def all_pages(ctx):
    return [f(ctx) for f in (home, apps, about, support, contact, privacy, terms)]
