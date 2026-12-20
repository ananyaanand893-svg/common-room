# The Common Room on Android 📱

This folder is the installable phone and tablet version of The Common Room. It's a
**Progressive Web App (PWA)**: once it's online, Chrome on Android can install it like
any other app, with its own icon, full screen and offline support.

## What's in it
| File | What it does |
|---|---|
| `index.html` | the app itself |
| `manifest.webmanifest` | tells Android the app's name, icon and colours |
| `sw.js` | lets the app open and work offline |
| `icon-*.png`, `apple-touch-icon.png` | the castle app icons |

## Step 1: Put it online (free, about 10 minutes)
The app needs a secure `https://` web address before Android will install it.
**GitHub Pages** is free and easy:

1. Sign in (or sign up) at **github.com**.
2. Click **+ → New repository**, name it e.g. `common-room`, choose **Public**, and click **Create repository**.
3. Click **uploading an existing file**, drag in **everything in this folder**, and click **Commit changes**.
4. Open **Settings → Pages**. Under *Branch*, choose **main** and **/ (root)**, then click **Save**.
5. After a minute your app is live at `https://YOUR-USERNAME.github.io/common-room/`.

> Other free hosts work too, such as Netlify Drop (drag the folder onto app.netlify.com/drop) or Cloudflare Pages.

## Step 2: Install it on your phone or tablet
1. On your Android device, open your app's address in **Chrome**.
2. Tap **⋮ → Install app** (or **Add to Home screen → Install**).
3. Open **The Common Room** from your home screen. The first time, create your profile.

## Signing in
- **Email and password:** create an account with your email, name and password, and sign in with your email after that.
- **One-time cloud setup (recommended):** open `config.js` on GitHub (click it, then ✏️ Edit), paste your Supabase
  **Project URL** and **anon public key** between the quotes, and click **Commit changes**. After that, every phone,
  tablet and laptop only asks for your **email and password**, and your notes follow you.
- **Private on each device:** your notes on each device are encrypted with your password.
  Your notes are **encrypted with your password** on the device. If you forget it, the
  profile can't be unlocked, so choose something memorable.
- **Keep me signed in:** skip the password on your own phone. Use **🔒 Sign out** on a shared tablet.
- **Cloud sync (optional):** in **Settings → ☁️ Cloud sync** you can sign in with email to keep
  your phone, tablet and computer in step. It uses a free **Supabase** project you create.
  The app shows the full setup steps and the one piece of SQL to paste in.

## What works in the phone app
Everything except the AI helpers: notes (with the Docs-style toolbar), flashcards, Learn,
Match and practice tests, study plans and the plan builder, mind maps, tasks and subtasks,
the timer with white, pink and brown noise, familiars, Python in The Burrow (needs internet
the first time) and all the comfort and dyslexia settings. Study podcast "Quick listen"
uses your phone's own voice.

AI features (Claude and Local AI) stay in the computer version.

## Optional: a real Play Store / APK app
Once your app is online, go to **pwabuilder.com**, paste your app's address, and choose
**Package for stores → Android**. It builds a signed Android package (APK/AAB) you can
install directly or publish on Google Play (Google charges a one-time $25 developer fee to publish).

## Updating the app
When you get a new version, upload the new files over the old ones on GitHub. The app
updates itself the next time it's opened with an internet connection.
