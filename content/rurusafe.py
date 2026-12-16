"""RuruSafe: overview, help guide, FAQ and privacy policy.

The help guide and privacy policy follow the text inside the app (repo paulburrett-maker/videodownloader,
Help.kt and PrivacyPolicy.kt, RuruSafe edition). Update both together.
"""
from content.html import p, ul, ol

NAME = "RuruSafe"
SLUG = "rurusafe"
ICON = "🦉"
STATUS = "Coming soon to Google Play"
PRICE = "To be announced"
SUMMARY = "A private, encrypted vault for your videos, pictures, music and notes, with a private browser and a panic wipe."
HEADLINE = "A private vault for your videos, pictures and music"
LEAD = ("The ruru (morepork) keeps watch through the night. RuruSafe keeps your private photos, videos, music and notes "
        "encrypted on your phone, out of the Gallery, and locked behind your fingerprint.")

OVERVIEW = """
<p><span class="badge">""" + STATUS + """</span></p>
<h2>What it does</h2>
<ul class="ticks">
<li><strong>Encrypted vault:</strong> everything you import or save is encrypted on your phone with a key held in its secure hardware, under random file names, and kept out of your Gallery.</li>
<li><strong>Lock with fingerprint, face or PIN:</strong> the Library, Browser and Settings each unlock separately and lock again when you leave.</li>
<li><strong>Add from anywhere:</strong> import files, share into the vault from Gallery or WhatsApp, or watch a folder for new files.</li>
<li><strong>Built-in players:</strong> video, music with playlists and a sleep timer, picture slideshows, and casting to your TV.</li>
<li><strong>Private browser:</strong> no history, ads and trackers blocked, and everything wiped when you leave.</li>
<li><strong>Private notes:</strong> encrypted text notes alongside your files.</li>
<li><strong>Photo locations removed</strong> when a photo leaves the app, so a picture can't give away where you live.</li>
<li><strong>Encrypted backup:</strong> save the whole vault to one password-locked file, and restore it on a new phone.</li>
<li><strong>Wipe everything:</strong> press and hold to destroy the vault's key instantly, even while the app is locked. Optional auto-wipe if the app goes unused.</li>
</ul>
<h2>Your privacy</h2>
<p>No ads, no tracking, no accounts. RuruSafe has no server of its own, and nothing in your vault is ever sent to us. Read the <a href="/rurusafe/privacy/">privacy policy</a>.</p>
<h2>Learn more</h2>
<div class="btns"><a class="btn" href="/rurusafe/help/">Read the help guide</a><a class="btn ghost" href="/rurusafe/faq/">Questions and answers</a></div>
"""

HELP = [
    ("start", "Getting started", [
        ("getting-started", "Getting started",
         p("RuruSafe keeps your videos, pictures and music in an encrypted vault on this phone.")
         + ul("⋮ → <strong>Import videos, pictures or music</strong> to move files in.",
              "Or pick a watched folder in Settings and new files are offered to you each time you open the app.")
         + p("The app has two tabs: <strong>Library</strong> (everything in the vault) and <strong>Browse</strong> (private browser).")),
        ("library", "The Library",
         p("Everything you've imported or saved.")
         + ul("Filter by folder (📁 chip), type (Videos, Pictures, Music), ♥ Favourites, and sort (Newest, Oldest, Biggest, A–Z).",
              "Search finds titles, folders and tags.",
              "Tap an item to play or view it. ⋮ on an item: Tags, Rename, Move to folder, Save to phone, Share, Delete.",
              "Long-press to select several, then: Folder, Tags, Favourite, To phone, or Delete.",
              "Free up space lists everything biggest first so you can tick what to delete.")),
        ("tags", "Favourites, tags and smart folders",
         ul("♡ on an item makes it a favourite.",
            "Tags are your own labels. Add them with ⋮ → Tags. The app also adds automatic tags: type (#video, #music, #picture) and format (#mp4, #mp3…).",
            "Folders hold items you move into them.",
            "Smart folders (✨) fill themselves using a rule, like 'tag #running' or 'favourite pictures'. Nothing is moved, and an item can be in several. Make them in the folder chip → Manage folders.")),
    ]),
    ("adding", "Adding to the vault", [
        ("encrypted", "How your files are protected",
         p("Everything you import or save is encrypted, as are your list, folder names, tags and preview pictures.")
         + '<div class="callout"><strong>Important:</strong> uninstalling the app destroys everything encrypted, for good. To keep something, use ⋮ → Save to phone first (or select several → To phone), or make a backup.</div>'),
        ("import", "Importing and the watched folder",
         p("⋮ → <strong>Import videos, pictures or music</strong> lets you pick files to move into the encrypted vault. You can remove the originals; only the copy on this phone is removed, not cloud backups (Google Photos, OneDrive…) or copies you've sent.",
           "Settings → <strong>Watched folder</strong>: pick one folder and the app checks it for new files each time it opens. It asks first, or imports automatically if you turn that on.")),
        ("share-in", "Adding from other apps",
         p("In Gallery, WhatsApp, Files and most other apps, tap Share on a photo, video or song and choose <strong>Add to vault</strong>. You'll see the usual import screen, where you can also remove the original.")),
    ]),
    ("playing", "Watching, listening and viewing", [
        ("video", "Video player controls",
         p("Tap the video to show the controls.")
         + ul("<strong>1×</strong> sets the speed (half to double).",
              "<strong>☾</strong> is a sleep timer: stop after 15 minutes to an hour, or at the end of the video.",
              "<strong>⧉</strong> keeps the video playing in a small floating window while you use other apps. With the lock off, pressing Home while a video plays does this too.",
              "Swipe up or down on the left side for brightness, on the right side for volume.")),
        ("music", "Music player",
         p("Tap a song, or pick the Music filter and tap Play all or Shuffle (works with folders, tags and smart folders). Music keeps playing with the screen off, with controls in the notification, lock screen and Bluetooth headphones.",
           "Tap the mini player for Now playing: seek, shuffle, repeat, speed, the queue (reorder or remove), and a sleep timer.")),
        ("playlists", "Playlists",
         p("In the Library, pick the Music filter and tap <strong>+ New playlist</strong>. Add songs with ⋮ → Add to playlist on a song, or + Songs inside the playlist. Tap a playlist to play, shuffle, reorder or rename it. Deleting a playlist keeps the songs.")),
        ("pictures", "Pictures and slideshows",
         p("Tap a picture to view it full screen; pinch to zoom, double-tap to reset. Pick the Pictures filter and tap Slideshow, choose seconds per picture (default 5) and shuffle. During the show: tap the sides to go back or forward, the middle for controls.")),
        ("cast", "Casting to your TV",
         p("Videos, music and slideshows have a Cast button for Chromecast and Google TV. Your phone must be on the same Wi-Fi as the TV, and the player stays open while casting. Encrypted files are decrypted as they stream; no copy is saved.")),
    ]),
    ("browser", "Private browser", [
        ("browse", "Using the private browser",
         p("The Browse tab is a private browser with up to 5 tabs and bookmarks (★). It keeps no history, and wipes cookies, logins and cache when you leave the app. Ads and trackers are blocked, except on YouTube.")
         + ul("Long-press a picture to save it, encrypted.",
              "If a site complains about ad blocking, ⋮ → Allow ads on this site.",
              "Settings → Privacy → Close browser when you leave it: moving to another tab closes all browser tabs and wipes their data (and locks the browser, with the lock on).")),
    ]),
    ("extras", "Notes, storage and photo locations", [
        ("notes", "Private notes",
         p("⋮ → <strong>Private notes</strong> keeps text notes encrypted on this phone, like the rest of the vault. They're included in backups and removed by Wipe everything. With the lock on, they need unlocking.")),
        ("storage", "Storage and duplicates",
         p("⋮ → <strong>Storage and duplicates</strong> shows how much space videos, music and pictures take, and your biggest files. Find duplicates checks for files that are exactly the same and offers to delete the extra copies (the oldest is kept unless you change the ticks).")),
        ("locations", "Photo locations",
         p("Photos often carry where they were taken and which phone took them. With Settings → Saving → <strong>Remove photo locations</strong> on (it's on to start with), that's removed whenever a photo leaves the app: Save to phone or Share.")
         + ul("A folder can override it: Library → Folders → Photo locations (Follow setting, Always remove, Always keep).",
              "When sharing a photo you can change it for that one share.",
              "The vault copy is kept as it is, because it's encrypted. To remove it from the vault copy too, ⋮ → Remove location from vault copy.")),
    ]),
    ("backup", "Backup and restore", [
        ("backup-restore", "Backing up and restoring the vault",
         p("⋮ → Settings → Backup → <strong>Back up now</strong> saves everything in the vault into one file, locked with a password you choose: files, previews, names, folders, tags, favourites, bookmarks, notes and playlists.")
         + ul("Save it somewhere off the phone: a computer, Google Drive or a USB stick.",
              "On a new phone (or after reinstalling), Settings → Backup → Restore, pick the file and type the password.",
              "Nobody can open a backup without the password, including us. If you forget it, the backup can't be used.",
              "Restoring twice doesn't make copies: things already here are skipped.",
              "A backup is about as big as your vault. Keep the app open until it finishes.")),
    ]),
    ("security", "Lock, delete and wipe", [
        ("lock", "Lock the app",
         p("Settings → Privacy → <strong>Lock the app</strong> hides your Library, Browser and Settings until you unlock with fingerprint, face or PIN. It locks again when you leave the app, and ⋮ → Lock now locks straight away. While locked, notifications and the music player don't show titles, and the app is blanked in Recent apps (this also blocks screenshots).")),
        ("secure-delete", "Secure delete",
         p("Settings → Privacy → <strong>Secure delete</strong> overwrites files with random data before deleting them, including preview pictures. It's slower for big files. It only reaches files the app still manages; it can't touch copies you've moved, shared or that were saved before a reinstall. Phones also encrypt everything, so deleted files are already very hard to recover; this is an extra layer.")),
        ("wipe", "Wipe everything (how and when to use it)",
         p("⋮ → <strong>Wipe everything…</strong> then press and hold the red button for 2 seconds. It works even while the app is locked, so you can use it quickly if you need to.", "What happens, in this order:")
         + ol("Music stops.",
              "The encryption key is destroyed, so every file in the vault becomes unreadable instantly.",
              "Your list, folders, tags, smart folders, bookmarks, preview pictures and problem log are erased.",
              "Files the app saved to your phone's folders are overwritten and deleted.")
         + p("What it can't reach: copies you've moved, copied, shared or backed up, and files saved before the app was reinstalled. Delete those yourself.",
             "It can't be undone. Settings stay as they are.")),
        ("auto-wipe", "Auto-wipe if unused",
         p("Settings → Privacy → <strong>Auto-wipe if unused</strong> (off by default). Choose 7, 14, 30, 60 or 90 days. If the app isn't used for that long, it does a Wipe everything by itself, even if it's never opened again. With the lock on, only unlocking counts as using it. You get a plain reminder notification a day before.")),
    ]),
    ("help", "Updates and problems", [
        ("updates", "Updates and reporting a problem",
         p("Updates come through Google Play.",
           "⋮ → <strong>Report a problem</strong> shows a private error log (no web links) you can copy and paste into a <a href=\"/support/?app=RuruSafe#ticket\">support ticket</a>.")),
        ("seek", "I can't skip through a video",
         p("Some video files have no index, so they can't be skipped through. The player tells you when this happens and offers to fix the file, which adds an index without changing the picture or sound.")),
        ("privacy-short", "Privacy in short",
         p('No ads, no tracking, no accounts. Nothing is sent anywhere except to the sites you browse, DuckDuckGo for browser searches, and Google Play services when you cast. See the <a href="/rurusafe/privacy/">privacy policy</a> for the full details.')),
    ]),
]

FAQ = [
    ("Can you see what's in my vault?", p("No. It's encrypted on your phone with a key held in the phone's secure hardware. Nothing in it is ever sent to us.")),
    ("What happens if I uninstall RuruSafe or lose my phone?", p("Android deletes the vault's key with the app, so everything in the vault is gone for good. Make regular backups (Settings → Backup) and keep them off the phone.")),
    ("I forgot my backup password. Can you help?", p("Sorry, no. The password is never stored anywhere, so nobody can open the backup without it, including us.")),
    ("Will my photos still show in Gallery?", p("Not once they're in the vault. Files in the vault are encrypted under random names, so Gallery and other apps can't see them. If you remove the originals when importing, they disappear from Gallery too.")),
    ("Does the private browser block ads on YouTube?", p("No. RuruSafe blocks ads and trackers everywhere except YouTube.")),
    ("Does it work without the internet?", p("Yes. The vault, players and notes all work offline. Only the browser and casting use the network.")),
    ("Is there an iPhone version?", p("Not yet.")),
]

PRIVACY_DATE = "12 December 2026"
PRIVACY = [
    ("In short", p("RuruSafe does not collect, store or share any personal information. There are no ads, no analytics, no tracking and no accounts.")),
    ("What stays on your phone", p("Your vault, settings, folder names, tags, bookmarks and preview pictures are kept only on this phone. They are never sent to us or anyone else. Everything in the vault is encrypted with a key held in your phone's secure hardware.")),
    ("Who the app connects to",
     ul("Websites you visit in the private browser, like any browser. Searches typed there go to DuckDuckGo. Known ad and tracking sites are blocked, except on YouTube. The browser keeps no history, and its cookies, logins and cache are wiped when you leave the app. Bookmarks are stored encrypted. A file you choose to save from a website is encrypted into the vault.",
        "Your TV, when you cast. Google Play services on your phone finds Chromecast and Google TV devices on your home Wi-Fi under Google's privacy policy. The video goes straight from your phone to your TV over your home network.")
     + p("Nothing else. The app has no server of its own. Updates come from Google Play.")),
    ("Problem reports", p("The app keeps a short log of errors on this phone, with web links removed. It's never sent anywhere. \"Report a problem\" lets you see it and copy it yourself if you want help. \"Wipe everything\" clears it.")),
    ("Permissions", p("Internet (for the browser and casting), network status (to find your TV), playing music in the background and, if you allow it, notifications. The app can't access your contacts, location, camera or microphone. It only sees photos, videos or music that you pick yourself to import, or the one folder you choose to watch.")),
    ("Backups", p("A backup is made only when you ask, and saved only where you choose (for example your computer or cloud storage). It's encrypted with a password you pick, which isn't stored anywhere. Nobody can open it without that password, including us. Where you keep it is up to you, and that service's own privacy policy applies.")),
    ("Photo locations", p("By default, when you save or share a photo, the app removes where it was taken and which phone took it. This happens on your phone; nothing is sent anywhere.")),
    ("You're in control", p("You can delete items, free up space, or use \"Wipe everything\". These reach only what the app still manages: the vault, your list and folders, and files it saved to your phone for you.",
                            "The app can't delete copies you've moved, copied or shared, or files saved before it was reinstalled. Delete those with your Files app.",
                            "Importing encrypts a copy into the vault. Removing the originals only affects the copy on this phone, not cloud backups.",
                            "Uninstalling permanently removes everything in the vault, because Android deletes the unlock key with the app. Save anything you want to keep first. Files saved to your phone's normal folders stay after uninstalling.")),
    ("Auto-wipe", p("If you turn on \"Auto-wipe if unused\", a check on your phone wipes everything when the app hasn't been used for the time you chose. It's off unless you turn it on.")),
    ("Children", p("RuruSafe is not designed for children and doesn't knowingly collect anything from anyone.")),
    ("Changes", p("If this policy changes, the new version will be in the app and at nisabasystems.com/rurusafe/privacy with a new date.")),
    ("Questions", p('Contact Nisaba Systems at <a href="mailto:support@nisabasystems.com">support@nisabasystems.com</a>, or <a href="/support/?app=RuruSafe#ticket">raise a support ticket</a>.')),
]
