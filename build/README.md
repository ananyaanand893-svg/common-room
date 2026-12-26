# How the app is built

The Common Room is one HTML file. These scripts make it from `original.html` by applying patches in order.

## Rebuild
```bash
python3 build/build.py          # makes build/dist/common-room.html (the Claude artifact version)
python3 build/build_android.py  # makes index.html, The-Common-Room.html, manifest and sw.js in the repo root (the live site)
```
Then commit and push, and GitHub Pages updates the live app.

## How the patches work
- `lib.py` has `Doc.rep(old, new)`, which replaces text that must appear **exactly once**. If not, the build stops and says which patch failed.
- `p1_css.py` … `p28_nocloud.py` each change one area: notes, flashcards, the timer, sign-in, backups and so on. `build.py` lists the order.
- `p20`–`p25` once added cloud sign-in. `p28_nocloud` removes it again, because the app uses **no cloud service**.
- `study_buddy.py` is the Python study buddy (runs in the browser through Pyodide).
- `install_btn.html` is the "📲 Install app" button added to the web version.
- `fonts/` holds the dyslexia-friendly fonts, which are embedded so they work offline (SIL Open Font License).

To change the app, add a new patch (for example `p29_something.py` with an `apply(d)` function) and add it to both lists in `build.py`.
