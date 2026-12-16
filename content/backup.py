"""Nisaba Backup: overview, help guide, FAQ and privacy policy.

Keep this in step with the app (repo paulburrett-maker/open-backup) when features change.
"""
from content.html import p, ul, ol

NAME = "Nisaba Backup"
SLUG = "backup"
ICON = "💾"
STATUS = "Coming soon to Google Play"
PRICE = "Free, with a one-off Pro upgrade"
SUMMARY = "Backs up WhatsApp, photos, any folder, contacts, texts and calls to storage you choose: Google Drive, OneDrive, Dropbox, an SD card or USB drive."
HEADLINE = "Back up your phone to storage you choose"
LEAD = ("WhatsApp, photos, any folder, contacts, texts and call history, saved to your own Google Drive, OneDrive, "
        "Dropbox, SD card or USB drive. Only changes are sent, so it uses very little data.")

OVERVIEW = """
<p><span class="badge">""" + STATUS + """</span></p>
<h2>Why Nisaba Backup</h2>
<p>Free cloud space runs out fast, especially with WhatsApp and years of photos. Nisaba Backup lets you put your backups wherever you have room, including storage you already pay for, and brings everything back on a new phone.</p>
<ul class="ticks">
<li><strong>Your storage, your choice:</strong> Google Drive, OneDrive, Dropbox, the phone itself, an SD card or a USB drive.</li>
<li><strong>Low data use:</strong> the first backup copies everything; after that only new and changed files are sent, and the same file is never stored twice.</li>
<li><strong>On a schedule:</strong> daily or weekly, or with Pro as often as every 15 minutes. Wi-Fi only by default, and optionally only while charging.</li>
<li><strong>Versions:</strong> each backup that finds changes is kept as a version, so you can go back to how things were.</li>
<li><strong>Password protection (Pro):</strong> files are encrypted on your phone before they leave it. Your storage provider, and we, can't read them.</li>
<li><strong>Contacts, texts and call history (Pro):</strong> back them up, read them in the app, and put them back.</li>
<li><strong>New phone:</strong> sign in to the same storage and bring everything back, with your backup jobs set up again.</li>
<li><strong>Free up space (Pro):</strong> remove photos and videos from the phone once they're safely backed up and checked.</li>
<li><strong>A full record:</strong> History shows every backup and restore, file by file.</li>
</ul>

<h2>Free and Pro</h2>
<div class="table-scroll"><table class="plain">
<thead><tr><th></th><th>Free</th><th>Pro (one-off purchase)</th></tr></thead>
<tbody>
<tr><td>Backups</td><td>1</td><td>Unlimited</td></tr>
<tr><td>How often</td><td>Daily or weekly</td><td>Every 15 minutes to weekly</td></tr>
<tr><td>Versions kept</td><td>3</td><td>5 to 100, or all</td></tr>
<tr><td>Restore, photo browser, alerts, app lock</td><td>✓</td><td>✓</td></tr>
<tr><td>Password protection</td><td></td><td>✓</td></tr>
<tr><td>Contacts, texts and call history</td><td></td><td>✓</td></tr>
<tr><td>Free up space</td><td></td><td>✓</td></tr>
<tr><td>Second copy in another place</td><td></td><td>✓</td></tr>
</tbody></table></div>

<h2>Your privacy</h2>
<p>Your files go straight from your phone to your own storage. Nisaba Backup has no servers, no adverts, no analytics and no account with us. Read the <a href="/backup/privacy/">privacy policy</a>.</p>

<h2>Learn more</h2>
<div class="btns"><a class="btn" href="/backup/help/">Read the help guide</a><a class="btn ghost" href="/backup/faq/">Questions and answers</a></div>
"""

HELP = [
    ("start", "Getting started", [
        ("first-backup", "Set up your first backup",
         p("The first time you open the app, a short setup walks you through four steps:")
         + ol("<strong>What do you want to protect?</strong> Tick WhatsApp, Camera photos and videos, other folders, or phone data such as contacts.",
              "<strong>Where should backups go?</strong> Choose Google Drive, OneDrive, Dropbox, or a folder on the phone, SD card or USB drive, and sign in if asked.",
              "<strong>Allow folder access.</strong> Android asks you to allow each folder. Just tap <em>Use this folder</em>, then <em>Allow</em>.",
              "<strong>Password (optional, Pro).</strong> Choose a password of at least 8 characters to encrypt the backup. Write it down: without it, nobody can open the backup.")
         + p("Then tap <em>Create and back up now</em>. The first backup copies everything, so it can take a while on a big phone. Leave it on Wi-Fi and charging if you can.")),
        ("pages", "Finding your way around",
         ul("<strong>Home</strong>: the status of every backup, and recent activity.",
            "<strong>Backups</strong>: create, change and delete backups, and manage cloud accounts.",
            "<strong>Restore</strong>: bring files and phone data back from any version.",
            "<strong>History</strong>: a record of every backup, restore and settings change.")),
        ("storage-choice", "Choosing where to back up",
         ul("<strong>Google Drive</strong>: saved in a <em>Nisaba Backup</em> folder in My Drive. The app can only see the folder it creates, nothing else in your Drive.",
            "<strong>OneDrive</strong>: saved in OneDrive › Apps › Nisaba Backup.",
            "<strong>Dropbox</strong>: saved in the app's own folder under Dropbox › Apps.",
            "<strong>This phone, an SD card or a USB drive</strong>: any folder you pick. A backup on the same phone won't help if the phone is lost, so use it as a second copy.")
         + p("You pay your storage provider for the space, not us. Backups are stored in an efficient format, so you won't see your photos as normal files in OneDrive or Dropbox: you restore them through the app.")),
    ]),
    ("backups", "Backups", [
        ("jobs", "Creating and editing backups",
         p("Each backup has its own folders, destination, schedule, Wi-Fi setting and number of versions. For example, <em>WhatsApp → OneDrive every 30 minutes</em> and <em>Photos → Dropbox daily</em>.",
           "Go to <strong>Backups</strong> and tap a backup to change it, or add a new one (more than one backup needs Pro).")),
        ("folders", "Choosing folders",
         p("One-tap choices are WhatsApp, Camera (DCIM), Pictures, Videos, Music and Documents. Each opens Android's folder picker in the right place. You can add any other folder too.",
           "If you add a folder that's the same as, inside, or containing one already in the backup, the app asks first. Folders also backed up by another job are noted, which is fine: two copies in two places is good practice.")),
        ("schedule", "Schedule, Wi-Fi and charging",
         ul("Automatic backups run daily or weekly (free), or every 15 or 30 minutes, or every 1, 2, 6 or 12 hours (Pro). 15 minutes is the shortest Android allows.",
            "<strong>Wi-Fi only</strong> is on to start with and applies to every backup and restore.",
            "<strong>Only while charging</strong> is optional.",
            "Android may delay a scheduled backup a little to save battery.")),
        ("versions", "Versions",
         p("Every backup that finds changes saves a version. You choose how many to keep: 3 on the free version, or 5 to 100 or all with Pro. Older versions are removed automatically.",
           "Files you delete on the phone stay restorable from older versions until those versions are removed.")),
        ("leave-out", "Leaving files out",
         p("Thumbnails, caches and trash folders are left out to start with. You can also leave out files over a chosen size, and your own patterns such as <code>*.apk</code> or <code>Sent/*</code>.")),
        ("password", "Password protection (Pro)",
         p("Chosen when you create a backup, before its first run. Files and file lists are encrypted on your phone with AES-256 before they're uploaded, and file names are hidden too, so your storage provider can't tell what you have.")
         + '<div class="callout"><strong>Keep your password safe.</strong> We never see it and can\'t reset it. If it\'s lost, the backup can\'t be opened. Save a recovery sheet (Settings › Save recovery sheet) and keep it away from your phone.</div>'),
        ("second-copy", "A second copy (Pro)",
         p("In a backup's settings, <strong>Second copy</strong> saves the same backup to a second place too, for example OneDrive and an SD card, so one failing never loses everything.")),
        ("check", "Checking a backup",
         p("On the Backups page each backup shows the storage it uses. <strong>Check this backup now</strong> downloads a sample of the latest version and verifies every byte against what was saved.")),
    ]),
    ("phone-data", "Contacts, texts and calls", [
        ("phone-data-backup", "Backing up contacts, texts and call history (Pro)",
         p("Add them to a backup like a folder. Contacts are saved as a standard .vcf file, and texts and calls by month, so each backup only sends the current month.",
           "Texts and call history are in the Google Play version of the app only. MMS pictures aren't backed up yet.")),
        ("phone-data-view", "Reading and putting them back",
         p("Go to <strong>Restore</strong>, choose a backup and a version, then <strong>View</strong>:")
         + ul("<strong>Contacts</strong>: search them, and import any into your Contacts app with one tap.",
              "<strong>Texts</strong>: read them as conversations. To put them back, the app briefly becomes your default messaging app, adds the texts that aren't already there, then takes you to Settings to switch back.",
              "<strong>Calls</strong>: a button adds missing calls back to the phone's call history.")),
    ]),
    ("restore", "Restoring", [
        ("restore-files", "Restoring files",
         ol("Go to <strong>Restore</strong> and pick a backup by its name.",
            "Pick a version (the newest is at the top).",
            "Pick a folder from it, then choose where to put it.")
         + p("The backup always wins: any file on the phone that's different is replaced with the backup copy. Files that are exactly the same are skipped, to save data. The restore report in History says why each file was or wasn't restored.")),
        ("photos", "Browsing photos in a backup",
         p("You can look through the photos and videos in any version before restoring, and tap <em>Change</em> to look at other versions.")),
        ("whatsapp-restore", "Restoring WhatsApp",
         p("Install WhatsApp on the phone first and open it once, so its folder exists, then restore the WhatsApp folder into it. On some phones the WhatsApp folder can't be picked until WhatsApp has created it; the Restore screen explains the workaround.")),
    ]),
    ("new-lost", "New or lost phone", [
        ("new-phone", "Moving to a new phone",
         ol("Install Nisaba Backup on the new phone.",
            "Tap <strong>New phone? Bring everything back</strong> (or Restore › <em>Find other backups</em>).",
            "Sign in to the same account, or choose the drive, your old phone backed up to, and tick your backups.",
            "For password-protected backups, enter the password or the recovery key from your recovery sheet.")
         + p("Your files restore in the background, with progress on Home, and your backups are set up to carry on from the new phone. Android will ask you to allow each folder again.")),
        ("lost-phone", "If your phone is lost or stolen",
         p("Settings › <strong>Lost your phone? What to do</strong> gathers the steps in one place:")
         + ul("Find, lock or erase the phone with Google's Find My Device.",
              "Remove the lost phone's access to your Google, Microsoft or Dropbox account.",
              "On your new phone, bring everything back.")),
        ("recovery-sheet", "Recovery sheet",
         p("Settings › <strong>Save recovery sheet (PDF)</strong> lists which account your backups are in and what's in each, plus the recovery key for protected backups. Print it or keep it somewhere safe, away from your phone.")),
    ]),
    ("space", "Free up space (Pro)", [
        ("free-space", "Removing photos once they're backed up",
         p("<strong>Free up space on this phone</strong> removes photos and videos that are already safe in your backup:")
         + ul("Only files in your latest backup, exactly as they are on the phone.",
              "Each one is downloaded back and checked before it's removed from the phone.",
              "They're kept permanently in the backup and never deleted by the app, so you can always restore them.",
              "Every removed file is listed in History.")),
    ]),
    ("settings", "Alerts, app lock and history", [
        ("alerts", "Problem alerts",
         p("In Settings, turn on notifications for when a backup or check fails, or when an automatic backup hasn't succeeded for 1 to 14 days.")),
        ("app-lock", "App lock",
         p("Settings › App lock asks for your fingerprint, face or PIN to open the app, since it can show your texts, calls and contacts.")),
        ("history", "History and logs",
         p("History lists every backup, restore and settings change, with a record of each file: uploaded, unchanged, restored or failed, and why. You can save it as a text file. A summary of each run is also saved with the backup itself.")),
    ]),
    ("problems", "Troubleshooting", [
        ("first-slow", "The first backup is taking a long time",
         p("The first backup copies everything, and big phones can hold a lot. Keep the phone on Wi-Fi and charging. On Android 15, background syncing is limited to about 6 hours a day, so a very large first backup may take two days. Later backups are quick.")),
        ("cant-pick", "I can't pick a folder",
         p("Some phone makers block certain folders, such as <code>Android/media</code>, in Android's folder picker. Choose the closest folder you can, and tell us your phone model in a support ticket.")),
        ("not-running", "Automatic backups aren't running",
         ul("Check Wi-Fi only and Only while charging in the backup's settings.",
            "Some phones stop apps running in the background to save battery. In Android Settings › Apps › Nisaba Backup › Battery, choose <em>Unrestricted</em>.",
            "Turn on problem alerts so you hear about it next time.")),
        ("cant-see-files", "I can't see my files in OneDrive, Dropbox or Google Drive",
         p("That's expected. Backups are stored as numbered chunks of data so the same file is never uploaded twice, and versions can share files. Restore through the app to get them back.")),
        ("lost-password", "I forgot my backup password",
         p("Use the recovery key on your recovery sheet. Without the password or recovery key the backup can't be opened, by us or anyone else.")),
        ("still-stuck", "Still stuck?",
         p('<a href="/support/?app=Nisaba+Backup#ticket">Raise a support ticket</a>. Tell us your app version (bottom of Settings), your phone model, and what you see in History.')),
    ]),
]

FAQ = [
    ("Can you see my files?", p("No. Files go straight from your phone to your own storage. We have no servers, and with password protection even your storage provider can't read them.")),
    ("How much does it cost?", p("The app is free for one daily or weekly backup. Pro is a one-off purchase on Google Play that unlocks everything else. Your storage provider may charge for space; that's between you and them.")),
    ("Does it back up WhatsApp chats?", p("It backs up the WhatsApp folder on your phone, which holds WhatsApp's own encrypted chat backup and all your media. On a new phone, restore that folder before setting up WhatsApp, and WhatsApp can then offer to restore your chats from it.")),
    ("Will it use up my mobile data?", p("Not with Wi-Fi only on, which is the default. Even on mobile data, only new and changed files are sent after the first backup.")),
    ("Does it need access to all my files?", p("No. It only sees the folders you choose through Android's folder picker, and the phone data you allow.")),
    ("What happens if I uninstall the app?", p("Your backups stay in your storage. Reinstall, or install on a new phone, and use Find other backups to carry on.")),
    ("Is there an iPhone version?", p("Not yet.")),
]

PRIVACY_DATE = "16 December 2026"
PRIVACY = [
    ("In short", p("Nisaba Backup does not collect, store or share your personal information. There are no ads, no analytics, no tracking and no accounts with us. Your backups go from your phone straight to storage you choose.")),
    ("What the app handles", p("Only what you choose to back up: the folders you pick and, if you add them, your contacts, text messages and call history. These are read on your phone and copied to your chosen storage. They are never sent to us.")),
    ("Who the app connects to",
     ul("<strong>The storage you choose</strong>: Google Drive, Microsoft OneDrive or Dropbox, when you sign in to them. Each follows its own privacy policy. The app asks for the narrowest access each offers: on Google Drive only the folder it creates, and on OneDrive and Dropbox only the app's own folder.",
        "<strong>Google Play</strong>, to check whether you've bought Pro.")
     + p("Nothing else. The app has no server of its own. Backups to the phone, an SD card or a USB drive don't use the internet at all.")),
    ("Password protection", p("If you protect a backup with a password, files are encrypted on your phone before they're uploaded. The password is never stored or sent anywhere. Nobody can open the backup without it or its recovery key, including us.")),
    ("Contacts, texts and call history", p("Used only to back them up and put them back when you ask, as a feature you choose to turn on. They're never used for anything else, shared, or sent anywhere except your chosen storage.")),
    ("Permissions", p("Internet and network status (for cloud storage and Wi-Fi only), running in the background (so backups can finish), notifications (for progress and alerts) and, only if you add them to a backup, contacts, text messages and call log. Folder access goes through Android's folder picker, one folder at a time.")),
    ("Logs", p("The app keeps a history of backups and restores on your phone, and saves a summary of each run with the backup in your storage. It's never sent to us. You can save it and send it to us yourself if you want help.")),
    ("Your choices", p("You can delete any backup from the app or directly in your storage, remove the app's access in your Google, Microsoft or Dropbox account settings, and uninstall the app at any time. Backups in your storage stay until you delete them.")),
    ("Children", p("Nisaba Backup is not designed for children and doesn't knowingly collect anything from anyone.")),
    ("Changes", p("If this policy changes, the new version will be here and in the app with a new date.")),
    ("Contact", p('Nisaba Systems, <a href="mailto:support@nisabasystems.com">support@nisabasystems.com</a>.')),
]
