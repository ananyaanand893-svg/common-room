# The Common Room: project summary

*A short handoff of the whole build chat, for use as project knowledge. Last updated 26 Dec 2026.*

---

## 1. What it is
**The Common Room** is a study app for students, made as **one HTML file** (HTML, CSS and JavaScript together, about 790 KB with fonts embedded). It runs in three ways:

| Version | Where | Notes |
|---|---|---|
| **Web / phone app (PWA)** | https://the-common-room.github.io/common-room/ | Installable on Android, iPhone, Windows, Mac and Chromebook. Works offline and updates itself. |
| **Laptop download page** | https://the-common-room.github.io/common-room/download.html | "Install the app" (recommended), or download one offline file (`The-Common-Room.html`, which doesn't auto-update). |
| **Claude artifact** | https://claude.ai/artifact/GauWcxFunq99Nvf1ZmPDJz | Runs inside Claude and can be installed as a Claude desktop app. |

**Repository:** GitHub org `the-common-room`, repo `common-room`. It's public, with Pages on, served from the default branch. It was moved from `ananyaanand893-svg/common-room`, and the old name still redirects.

---

## 2. Features
- **Classes:** everything follows classes as they're added or deleted. Each class has links, study guides and its own study apps.
- **Notes:** Notion-style blocks, several note types, a Google Docs-style toolbar, page fonts, folders and export.
- **Flashcards:** decks by class with spaced repetition.
- **Study modes (like Quizlet):** Learn, Match, Practice test and Podcast (read aloud), built from study guides and flashcards.
- **Mind maps:** like MindView, with a text-outline editor and several layouts.
- **Tasks:** subtasks, dates in plain words ("tomorrow", "!1", "#CODE"), and Today / Upcoming / All tabs.
- **Study plans:** plan breakdowns, an interactive plan builder and a calendar.
- **Focus timer:** Pomodoro that rings when done, with white, pink and brown noise.
- **Familiars:** focus companions in the style of Focumon (the old Quests feature was removed).
- **AI helpers:** connect to Claude in the artifact, or a local AI through Ollama. There is no AI in the phone app.
- **Python study buddy:** about 300 lines (`study_buddy.py`) running in the browser through Pyodide.
- **Inclusive design:** light and dark mode, dyslexia-friendly fonts (OpenDyslexic, Atkinson Hyperlegible, Lexend), a reading ruler, text size controls, reduced motion, a hideable menu and quick neurodivergent-friendly setups.
- **Accounts:** private profiles on each device (email + password). Data is encrypted with the password (PBKDF2 + AES-GCM). There is no password recovery: a forgotten password means deleting the profile and restoring a backup.
- **Backup & sync** (Settings):
  - 🕒 **Daily snapshots** from the last 7 days, kept on the device (encrypted for profiles), with one-tap restore and an undo ("Before your last restore").
  - 🔄 **Auto backup file** (Chrome or Edge on laptops): the app updates a `.json` file after every change. Saving it in a Google Drive, OneDrive, iCloud or Dropbox folder gives a cloud copy.
  - 📤 **Phones:** one tap sends a backup to Google Drive or email through the share menu.
  - 💾 Manual save and restore, plus a gentle weekly reminder.
  - Moving to a new device: save a backup, then choose **📦 Restore a backup** on the sign-in screen.
- **Install button** in the app, with step-by-step help for each browser.

---

## 3. Firm decisions (don't undo these)
- ❌ **No Supabase or any cloud service.** Cloud sign-in and sync were fully removed.
- ❌ **No syncing to the Claude account.** The artifact's db/user capabilities stay off.
- ❌ **No `config.js`.**
- ✅ Push straight to the default branch, with **no pull requests**.
- ✅ Nothing is sent anywhere. The only outside requests are for fonts.

---

## 4. How it's built
The app is built by a Python patch pipeline:
- `build.py` reads `original.html` and applies patches `p1_css` … `p28_nocloud` in order. Each patch does exact text replacements that must match exactly once, using `lib.Doc.rep`.
- The output is `common-room.html`, which becomes the Claude artifact.
- `build_android.py` then makes the PWA files: `index.html`, `The-Common-Room.html`, `manifest.webmanifest`, `sw.js` and the icons. It also adds `install_btn.html`.

Key recent patches:
- `p27_autobackup`: snapshots, the auto backup file and phone sharing.
- `p28_nocloud`: removes all Supabase code. The earlier patches `p20`–`p25` added it.

> ✅ The build scripts are saved in the repo's **`build/`** folder, with a short guide in `build/README.md`. Run `python3 build/build.py`, then `python3 build/build_android.py`.

**Languages:** mostly JavaScript, then CSS, HTML and the Python study buddy. GitHub labels the repo "HTML" because everything is inside `.html` files.

---

## 5. Learning to code (separate project)
The user wants to **rebuild the app with their own code** to learn, with HTML, CSS and JS kept separate.
- **Course artifact:** "HTML in the Common Room", https://claude.ai/artifact/MgKJEHbWUwhBdP8MR9wTi7
- It has 37 interactive lessons. Part 1 (lessons 1–14) covers HTML basics. Part 2 (lessons 15–37) builds the **whole Common Room page in HTML**, about 1,170 lines.
- It has a live editor and preview, automatic checks, a "Tag doctor", quizzes, "show me the code", saved progress, an easy-read font and dark mode.
- The user codes in **VS Code** (on GitHub).
- **Next:** a CSS course, then a JavaScript course, built the same way.

---

## 6. Open ideas (not started)
- Publishing to the Google Play Store (through PWABuilder), with a privacy policy and a delete-account option.
- CSS and JavaScript courses.

---

## 7. How to work with me
Warm, friendly and clear. Use headings and short bullets, light emoji, and give a direct recommendation with the reason. Explain things simply, since I'm learning to code.
