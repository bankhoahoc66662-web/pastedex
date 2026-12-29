# English text for the Pastedex website. The other languages copy this structure key for key.
# Placeholders in {braces} are filled in by build.py: {price}, {version}, {min_os}, {contact},
# and {link_...} for links to other pages (for example {link_download}, {link_help_auto_paste}).

T = {
    "dir": "",  # English is served at the site root
    "html_lang": "en",
    "hreflang": "en",
    "label": "English",
    "short": "EN",
    "og_locale": "en_US",
    "date_format": "{month} {d}, {y}",
    "months": ["January", "February", "March", "April", "May", "June", "July", "August",
               "September", "October", "November", "December"],

    "ui": {
        "skip": "Skip to content",
        "menu": "Menu",
        "language": "Language",
        "home": "Home",
        "breadcrumbs": "Breadcrumb",
        "on_this_page": "On this page",
        "updated": "Updated",
        "related": "Related articles",
        "read": "Read article",
        "download_trial": "Download free trial",
        "nav": {
            "features": "Features",
            "pricing": "Pricing",
            "help": "Help",
            "guides": "Guides",
            "download": "Download",
            "faq": "FAQ",
        },
        "footer_columns": [
            ("Product", ["features", "pricing", "download", "changelog"]),
            ("Resources", ["help", "guides", "faq", "releases"]),
            ("Pastedex", ["about", "privacy", "support"]),
        ],
        "footer_links": {
            "features": "Features",
            "pricing": "Pricing",
            "download": "Download",
            "changelog": "What's new",
            "help": "Help Center",
            "guides": "Guides",
            "faq": "FAQ",
            "releases": "All releases",
            "about": "About",
            "privacy": "Privacy",
            "support": "Contact support",
        },
        "made_by": "Pastedex is made by Lâm Dũng, an independent developer in Hanoi, Vietnam.",
        "rights": "All rights reserved.",
        "cta_band": {
            "title": "Try Pastedex free for 14 days",
            "text": "No account and no credit card. Download it, copy as usual and see how much time you save.",
            "price": "${price} · pay once",
        },
        "not_found": {
            "title": "Page not found",
            "text": "The page you are looking for doesn't exist or has moved.",
            "home": "Go to the home page",
        },
    },

    # The app window drawn on the home page: (app, shortcut, time, text, is image, is pinned).
    "mock": {
        "search": "Type to search…",
        "items": [
            ("Notes", "⌘1", "2 min ago", "Launch checklist\n• Website copy\n• Screenshots\n• Pricing page", False, False),
            ("Safari", "⌘2", "5 min ago", "https://pastedex.com/", False, False),
            ("Preview", "⌘3", "1 hour ago", "", True, False),
            ("Mail", "⌘R", "Pinned", "Thanks for reaching out! I'll get back to you within 24 hours.", False, True),
        ],
    },

    "pages": {
        "home": {
            "title": "Pastedex — Clipboard Manager for Mac",
            "description": "Pastedex keeps everything you copy on your Mac. Search, pin and paste any text, link or image in a second. Private, fast and native. Try it free for 14 days.",
            "eyebrow": "Clipboard manager for Mac",
            "h1": "Everything you copy, one keystroke away.",
            "lead": "Pastedex remembers the text, links and images you copy on your Mac, so you can find them and paste them again in a second, without leaving the keyboard.",
            "price_button": "${price} · pay once",
            "meta": ["macOS {min_os} or later", "Apple silicon and Intel", "14 days free, no account"],
            "features": {
                "title": "Made for the way you work",
                "lead": "Fast, private and out of your way until you need it.",
                "more": "See all features",
                "items": [
                    ("keyboard", "Opens instantly", "Press <kbd>⇧⌘C</kbd> anywhere to open your history. Type a few letters, press <kbd>Return</kbd>, done."),
                    ("search", "Finds it as you type", "Exact, fuzzy or regular-expression search with highlighted matches. Even the text inside screenshots is searchable."),
                    ("pin", "Pin what matters", "Keep addresses, snippets and replies at the top, each with its own keyboard shortcut."),
                    ("cards", "Text, links, images and files", "Every item shows the app it came from and when you copied it, with a full preview one key away."),
                    ("lock", "Private by design", "Your history never leaves your Mac. No account, no cloud."),
                    ("paste", "Pastes where you type", "Turn on auto-paste and your pick goes straight into the app you are using, with or without formatting."),
                ],
            },
            "how": {
                "title": "Copy once. Find it any time.",
                "lead": "Nothing new to learn. Pastedex works quietly in the menu bar.",
                "steps": [
                    ("Copy as usual", "Press <kbd>⌘C</kbd> in any app. Pastedex keeps every item for you automatically."),
                    ("Open and search", "Press <kbd>⇧⌘C</kbd> and type a few letters of what you are looking for."),
                    ("Use it", "Press <kbd>Return</kbd> and it is ready to paste, or turn on auto-paste and it lands right where you were typing."),
                ],
            },
            "privacy": {
                "title": "Your clipboard is nobody else's business",
                "text": "Passwords, messages, client data: what you copy is personal. Pastedex keeps all of it on your Mac and never sends it anywhere.",
                "more": "Read the privacy policy",
                "points": [
                    "Stored only on your Mac: no account, no sync, no cloud",
                    "Text in images is read on your Mac, not on a server",
                    "Skip, mask or auto-delete passwords from password managers",
                    "Ignore the apps you choose, or pause with one click",
                ],
            },
            "pricing": {
                "title": "One price. Every feature.",
                "text": "Use Pastedex free for 14 days. If it earns a place on your Mac, buy it once for ${price}. No subscription.",
                "more": "See pricing details",
            },
            "faq_title": "Questions & answers",
            "faq_ids": ["trial", "privacy", "macs", "license-macs"],
            "faq_more": "More questions and answers",
        },

        "features": {
            "title": "Features — Pastedex Clipboard Manager for Mac",
            "description": "Instant search, pins, text in images, password protection, auto-paste and Shortcuts actions: everything Pastedex does to make copy and paste faster on your Mac.",
            "eyebrow": "Features",
            "h1": "A better clipboard for your Mac",
            "lead": "Pastedex adds a searchable history to the copy and paste you already use. Here is everything it can do.",
            "groups": [
                {
                    "title": "Find anything in a second",
                    "lead": "Your history is always one shortcut away, and search keeps up with your typing.",
                    "items": [
                        ("keyboard", "Opens wherever you are", "Press <kbd>⇧⌘C</kbd>, or any shortcut you choose, to open Pastedex next to your cursor, under the menu bar icon or in the middle of the screen."),
                        ("search", "Four ways to search", "Exact, fuzzy, regular expressions or a mix. Matching text is highlighted, so you see at a glance why an item came up."),
                        ("scan", "Text in images", "Pastedex reads the text in the screenshots and images you copy, right on your Mac, so you can find them by what they say."),
                        ("eye", "Preview before you paste", "Press <kbd>⌃Space</kbd> to see the whole text or image, which app it came from and how often you copied it."),
                    ],
                },
                {
                    "title": "Keep what matters close",
                    "lead": "Pins and shortcuts turn the things you paste every day into a single keystroke.",
                    "items": [
                        ("pin", "Pins with their own keys", "Pin addresses, templates and replies so they stay at the top or bottom. Each pin gets a key such as <kbd>⌘R</kbd>, and you can rename or edit it."),
                        ("hash", "Recent items by number", "Your nine latest items are always on <kbd>⌘1</kbd> to <kbd>⌘9</kbd> while Pastedex is open."),
                        ("sort", "Sorted your way", "Order by last copied, first copied or most copied, and keep as many items as you like. The default is 200."),
                        ("cards", "Clear, readable cards", "Each item shows the app it came from, when you copied it and up to five lines of content, with a color swatch for hex codes."),
                    ],
                },
                {
                    "title": "Private and under your control",
                    "lead": "You decide what Pastedex remembers, and none of it leaves your Mac.",
                    "items": [
                        ("lock", "Stays on your Mac", "Your history is stored on your Mac only. There is no account and no sync."),
                        ("key", "Careful with passwords", "Passwords that apps such as 1Password or Bitwarden mark as concealed can be skipped, masked, hidden from search or deleted after 15 minutes, an hour, a day or a week."),
                        ("filter", "Ignore apps and patterns", "Tell Pastedex to ignore certain apps, certain kinds of content, or any text that matches a regular expression."),
                        ("pause", "Pause with one click", "<kbd>⌥</kbd>-click the menu bar icon to pause, or <kbd>⌥⇧</kbd>-click to skip only the next copy. You can also clear the history every time you quit."),
                    ],
                },
                {
                    "title": "At home on your Mac",
                    "lead": "Native, light and made to feel like part of macOS.",
                    "items": [
                        ("paste", "Pastes where you type", "Pick an item and Pastedex pastes it straight into the app you are using, with or without its formatting."),
                        ("layers", "Works with Shortcuts", "Get, select and delete items or clear your history from your own shortcuts in the Shortcuts app."),
                        ("globe", "Speaks 40+ languages", "Pastedex is available in more than 40 languages, including English, Vietnamese and Chinese, and follows the language of your Mac."),
                        ("refresh", "Always up to date", "Pastedex checks for updates and installs them in one click. It runs natively on both Apple silicon and Intel Macs."),
                    ],
                },
            ],
        },

        "pricing": {
            "title": "Pricing — Pastedex for Mac",
            "description": "Pastedex costs $6.99, once. Try every feature free for 14 days, then buy one license for your Mac. No subscription.",
            "eyebrow": "Pricing",
            "h1": "Simple, honest pricing",
            "lead": "Try everything free for 14 days. If you like it, pay once and keep it.",
            "plan": {
                "amount": "",  # empty: the price; the FREE wording puts "Free" here
                "once": "one-time payment",
                "local": "",
                "includes": [
                    "Every feature, nothing held back",
                    "One license per Mac, and you can move it to a new Mac any time",
                    "Free updates for version 1",
                    "14-day free trial, no account needed",
                    "Email support from the developer",
                ],
                "buy": "Buy now — coming soon",
                "note": "Prices in US dollars. Local taxes may apply.",
            },
            "compare": {
                "title": "Free trial and full version",
                "cols": ["Free trial", "Full version"],
                "rows": [
                    ("Every feature", "Yes", "Yes"),
                    ("How long", "14 days", "No time limit"),
                    ("Your history and settings", "Kept", "Kept"),
                    ("Updates", "Yes", "Free for version 1"),
                    ("Account needed", "No", "No"),
                ],
            },
            "callout": "Pay once, no subscription. Each license key works on one Mac. When you switch Macs, remove the key on the old one and enter it on the new one. Entering a key the first time needs internet; after that the app works as usual.",
            "faq_title": "Pricing questions",
            "faq_ids": ["trial", "subscription", "buy", "license-macs", "updates", "lost-key"],
        },

        "download": {
            "title": "Download Pastedex for Mac — Free 14-Day Trial",
            "description": "Download Pastedex, the clipboard manager for Mac. Free for 14 days, no account needed. Install it in under a minute on macOS 14 or later.",
            "h1": "Download Pastedex",
            "lead": "Free for 14 days. No account, no email address, no credit card.",
            "thanks": "Thanks for downloading! Pastedex should start downloading in a moment.",
            "retry": "Didn't start? Click here.",
            "button": "Download for Mac",
            "version": "Version {version} · {date} · macOS {min_os} or later",
            "whats_new": "What's new",
            "steps_title": "Install in under a minute",
            "steps": [
                ("Open the file", "Double-click <b>Pastedex.dmg</b> in your Downloads folder."),
                ("Drag to Applications", "In the window that opens, drag <b>Pastedex</b> onto the <b>Applications</b> folder."),
                ("Open Pastedex", "Open it from Applications. The first time, macOS asks you to confirm, as shown below."),
                ("Copy and paste", "Copy as usual, then press <kbd>⇧⌘C</kbd> to bring anything back."),
            ],
            "first_launch": {
                "title": "Opening Pastedex for the first time",
                "text": "Pastedex is not notarized by Apple, so macOS shows a warning the first time you open it. You only need to do this once:",
                "steps": [
                    "Open Pastedex. When macOS says it can't verify the app, click <b>Done</b>.",
                    "Open <b>System Settings</b> and choose <b>Privacy &amp; Security</b>.",
                    "Scroll down, click <b>Open Anyway</b> next to the message about Pastedex and enter your Mac password.",
                    "Pastedex opens and shows a short welcome.",
                ],
                "why": "macOS shows this warning for apps that are not notarized by Apple. After you confirm once, Pastedex opens like any other app.",
            },
            "requirements_title": "Requirements",
            "requirements": [
                "macOS {min_os} Sonoma or later",
                "A Mac with Apple silicon or an Intel processor",
                "Works offline: an internet connection is only needed for updates and to enter a license key",
            ],
            "other": "Need an older version?",
            "all_versions": "All releases on GitHub",
            "guide": "Read the getting started guide",
        },

        "faq": {
            "title": "Pastedex FAQ — Questions and Answers",
            "description": "Answers about Pastedex: the free trial, licenses, privacy, passwords, the Accessibility permission, updates and uninstalling.",
            "eyebrow": "FAQ",
            "h1": "Questions and answers",
            "lead": "Everything people usually ask about Pastedex, in one place.",
            "contact": "Didn't find your answer? Email {contact} and you'll get a reply from the developer directly.",
            "all": [
                ("what", "What is Pastedex?",
                 "Pastedex is a clipboard manager for Mac. It keeps a history of the text, links, images and files you copy, so you can search for them and paste them again later."),
                ("macs", "Which Macs does Pastedex run on?",
                 "Any Mac with macOS {min_os} or later, with Apple silicon (M1 and newer) or an Intel processor."),
                ("languages", "Which languages is Pastedex available in?",
                 "The app is translated into more than 40 languages and follows the language of your Mac. This website is available in English, Vietnamese and Chinese."),
                ("shortcuts", "Does it work with the Shortcuts app?",
                 "Yes. Pastedex adds actions to get, select and delete items from your history and to clear it, so you can use them in your own shortcuts."),
                ("trial", "What happens after the free trial?",
                 "After 14 days Pastedex asks for a license key. Your history and settings are kept, so once you enter a key everything is exactly as you left it."),
                ("subscription", "Is Pastedex a subscription?",
                 "No. You pay once and the license is yours. Every update to version 1 is free."),
                ("buy", "How can I buy Pastedex?",
                 "Online checkout is coming soon. Until then you can use the free trial, or email {contact} if you would like a license now."),
                ("license-macs", "How many Macs can one license key be used on?",
                 "One Mac. When you switch Macs, click <b>Remove license</b> on the old one (Preferences → General), then enter the key on the new one. If the old Mac broke before you could do that, email {contact} and the key will be released for you."),
                ("updates", "Are updates free?",
                 "Yes, all updates to version 1 are free. Pastedex checks for them automatically, and you install them with one click."),
                ("lost-key", "I lost my license key. What can I do?",
                 "Email {contact} with the name or email address you used to buy Pastedex, and you'll get your key again."),
                ("privacy", "Does Pastedex send my clipboard anywhere?",
                 "No. Your history is stored only on your Mac. Pastedex goes online only to check for updates, to ask whether it is free right now, to count the Macs in use anonymously (you can turn this off in Preferences) and, if you have a license key, to confirm it. Nothing you copied is ever sent."),
                ("passwords", "What about the passwords I copy?",
                 "Password managers mark the passwords you copy as concealed. Pastedex can skip them entirely, mask them with dots, hide them from search or delete them automatically after a time you choose."),
                ("accessibility", "Why does Pastedex ask for Accessibility permission?",
                 "macOS requires this permission for any app that types for you. Pastedex uses it only to paste the item you pick into the app you are using. Without it, Pastedex still copies the item and you paste it with <kbd>⌘V</kbd>."),
                ("open-anyway", "Why does macOS ask me to confirm the first launch?",
                 "Pastedex is not notarized by Apple, so macOS asks you to confirm once in System Settings → Privacy &amp; Security → Open Anyway. <a href=\"{link_download}#first-launch\">See how</a>."),
                ("paste-not-working", "Auto-paste doesn't work. What should I check?",
                 "Make sure Pastedex is turned on in System Settings → Privacy &amp; Security → Accessibility. If it already is, remove it with the – button and add it again. <a href=\"{link_help_auto_paste}\">Step-by-step guide</a>."),
                ("shortcut", "The shortcut doesn't open Pastedex.",
                 "Another app may use the same shortcut. Click the Pastedex icon in the menu bar, open Preferences → General and record a different shortcut next to Open."),
                ("update", "How do I update Pastedex?",
                 "Pastedex checks for updates by itself. To check right away, open Preferences → General and click Check now."),
                ("uninstall", "How do I uninstall Pastedex?",
                 "Quit Pastedex from its menu bar icon, then drag it from Applications to the Trash. <a href=\"{link_help_troubleshooting}#uninstall\">How to remove everything</a>."),
            ],
            "groups": [
                ("General", ["what", "macs", "languages", "shortcuts"]),
                ("Buying and licenses", ["trial", "subscription", "buy", "license-macs", "updates", "lost-key"]),
                ("Privacy and security", ["privacy", "passwords", "accessibility", "open-anyway"]),
                ("Troubleshooting", ["paste-not-working", "shortcut", "update", "uninstall"]),
            ],
        },

        "changelog": {
            "title": "What's New in Pastedex — Changelog",
            "description": "Every Pastedex release and what changed in it, newest first.",
            "eyebrow": "Changelog",
            "h1": "What's new",
            "lead": "Every Pastedex release and what changed, newest first. Pastedex lets you know when an update is ready.",
            "latest": "Latest",
            "all": "Download older versions on GitHub",
            "notes": {
                "1.1.14": [
                    "Fixed the <b>missing ⌘1, ⌘2… labels</b> and pin letters on Macs that only have an input method installed, such as Vietnamese Telex.",
                ],
                "1.1.13": [
                    "New <b>anonymous count of the Macs in use</b>, so the author can tell whether the app is useful. It sends only a random code, the Pastedex version and the macOS version, at most once a day. You can turn it off in <b>Preferences → General</b>.",
                    "Fixed some texts that showed wrongly in 39 languages, for example under Sounds and License in Preferences.",
                ],
                "1.1.12": [
                    "Pastedex is now <b>free</b>: no license key and no time limit.",
                ],
                "1.1.11": [
                    "The copy time on each item is more precise in the first minute: <b>now</b>, then <b>10s ago</b>, <b>20s ago</b>... From one minute on it still reads \"5 minutes ago\", \"2 hours ago\", \"yesterday\".",
                ],
                "1.1.10": [
                    "Fixed the copy time on each item always saying <b>now</b>. The label now keeps up (\"5 minutes ago\", \"2 hours ago\", \"yesterday\") and is refreshed every time you open the panel.",
                ],
                "1.1.9": [
                    "License keys are now <b>tied to your Mac</b>: a key works on the number of Macs it allows (one by default). Entering a key the first time needs internet; after that the app works offline as usual.",
                    "Support for license keys <b>with an end date</b>, for testing. <b>Settings → General</b> shows the days left. To switch Macs, click <b>Remove license</b> on the old one and enter the key on the new one.",
                ],
                "1.1.8": [
                    "New button on picture items: <b>Paste the text in this picture</b>. Take a screenshot with writing on it and paste the writing as text (accented Vietnamese included).",
                    "When Pastedex does not have the Accessibility permission it needs to paste, it now says so in a dialog, with a button that opens Settings and the steps to fix it, instead of silently not pasting.",
                ],
                "1.1.7": [
                    "New sounds: turn on a sound when you copy and a sound when you paste, each on its own, in <b>Settings → General → Sounds</b>. Pick the sound, preview it and set the volume.",
                ],
                "1.1.6": [
                    "New <b>Paste as plain text</b> button on every copy that has formatting (bold, lists, font sizes…): it pastes just the text.",
                ],
                "1.1.5": [
                    "The Pastedex logo, in color, at the top left of the window.",
                    "A little more space between your copies, so they are easier to tell apart.",
                ],
                "1.1.4": [
                    "Pastedex now has its own code signature. If auto-paste stops working after this update, open <b>System Settings → Privacy &amp; Security → Accessibility</b>, remove Pastedex with <b>–</b>, then add it back with <b>+</b> (<a href=\"{link_help_auto_paste}\">step-by-step guide</a>).",
                    "Your history, settings and license key stay as they are.",
                ],
                "1.1.3": [
                    "Send feedback from Pastedex: choose <b>Feedback…</b> at the bottom of the window to report a problem, suggest a feature or ask a question.",
                    "The actions at the bottom of the window fit on one line without cutting off their names.",
                    "The website and Buy links open in your language.",
                ],
                "1.1.2": [
                    "New installer: open <b>Pastedex.dmg</b> and drag Pastedex into Applications.",
                    "A welcome window on first launch helps you set up the shortcut, auto-paste and opening at login.",
                    "Pastedex reminds you to move it into Applications if you open it straight from the download.",
                ],
                "1.1.1": [
                    "The About window now shows who makes Pastedex, with a Support link.",
                ],
                "1.1.0": [
                    "First release of Pastedex: clipboard history with instant search, pins, app icons and a 14-day free trial.",
                ],
            },
        },

        "help": {
            "title": "Pastedex Help Center",
            "description": "Guides for installing and using Pastedex: getting started, keyboard shortcuts, auto-paste, license keys and troubleshooting.",
            "eyebrow": "Help Center",
            "h1": "How can we help?",
            "lead": "Short, practical guides for installing, using and fixing Pastedex.",
            "faq": "Quick answers to the most common questions.",
            "changelog": "What changed in each version.",
            "support": "Email the developer.",
        },

        "guides": {
            "title": "Guides — Copy and Paste Smarter on Mac",
            "description": "Practical guides to the Mac clipboard: how to see your clipboard history, the copy and paste shortcuts worth knowing, and more.",
            "eyebrow": "Guides",
            "h1": "Copy and paste smarter on your Mac",
            "lead": "Practical tips about the Mac clipboard, whether you use Pastedex or not.",
        },
    },
}

# Free mode (FREE_MODE in build.py): the site says nothing about prices or selling. When selling is
# discussed later, set FREE_MODE = False in build.py and write these parts again.
FREE = {
    "ui": {
        "download_trial": "Download for free",
        "nav": {"pricing": "Free"},
        "footer_links": {"pricing": "Free"},
        "cta_band": {
            "title": "Use Pastedex for free",
            "text": "No account, no card. Download it, copy as usual and watch your history fill up.",
            "price": "Free, no account",
        },
    },
    "pages": {
        "home": {
            "description": "Pastedex keeps everything you copy on your Mac. Search, pin and paste any text, link or image in a second. Private, fast and native. Free.",
            "price_button": "Completely free",
            "meta": ["macOS {min_os} or later", "Apple silicon and Intel", "No account or card needed"],
            "pricing": {
                "title": "Free. Every feature.",
                "text": "Pastedex is free and has every feature, with no account and no license key. Use it and tell us what to improve, so it keeps getting better.",
                "more": "Learn more",
            },
        },
        "pricing": {
            "title": "Free — Pastedex for Mac",
            "description": "Pastedex is free: every feature, no account and no time limit.",
            "eyebrow": "Free",
            "h1": "Pastedex is free",
            "lead": "Every feature, no account, no time limit.",
            "plan": {
                "amount": "Free",
                "once": "",
                "local": "",
                "includes": [
                    "Every feature, nothing held back",
                    "No license key and no account",
                    "Free updates",
                    "Support straight from the author by email",
                ],
                "buy": "",
                "note": "",
            },
            "compare": {"title": "", "cols": ["", ""], "rows": []},
            "callout": "Found a bug or have an idea? Email {contact}. The author reads every message, and Pastedex gets better because of them.",
            "faq_title": "Frequently asked questions",
            "faq_ids": ["trial", "subscription", "buy", "updates"],
        },
        "download": {
            "title": "Download Pastedex for Mac — Free",
            "description": "Download Pastedex, the clipboard manager for Mac. Free, no account needed. Install it in under a minute on macOS 14 or later.",
            "lead": "Free. No account, no email address, no credit card.",
        },
        "faq": {
            "groups": [("Free and licenses", g[1]) if i == 1 else g for i, g in enumerate(T["pages"]["faq"]["groups"])],
        },
    },
    "faq": {
        "trial": ("Is Pastedex free?",
                  "Yes. Pastedex is free, with every feature, no account, no license key and no time limit."),
        "subscription": ("Is Pastedex a subscription?",
                         "No. Pastedex is free and has no subscription."),
        "buy": ("Do I have to buy Pastedex?",
                "No, Pastedex is free. Download it and start using it."),
        "updates": ("Are updates free?",
                    "Yes. Pastedex checks for new versions on its own and you just click to install."),
    },
}
