"""
study_buddy.py - your Python study companion inside The Common Room.

It reads your classes, flashcards, notes, tasks and focus sessions from the
app, and gives you commands you can type in The Burrow's Python terminal.

Type  help()  to see everything.
"""
import json
import random
import difflib
from datetime import date, datetime, timedelta
from collections import Counter

# The app hands us its data as JSON text, and collects any changes we make.
try:
    DATA = json.loads(APP_DATA)  # noqa: F821  (set by the app before running)
except NameError:
    DATA = {"classes": [], "decks": [], "notes": [], "tasks": [], "timer": {"log": []}}
_pending = []

STOP = set("""a an the and or but if then of to in on at for with by from is are was
were be been it its this that these those as into about than so such can will
not no do does did have has had you your i we they he she them our their what
which who how when where why all any each more most other some very just also""".split())


# ---------------------------------------------------------------- helpers
def _bar(value, biggest, width=24):
    """A text progress bar, e.g. ████████░░░░"""
    if biggest <= 0:
        return "░" * width
    filled = round(value / biggest * width)
    return "█" * filled + "░" * (width - filled)


def _class_name(class_id):
    for c in DATA.get("classes", []):
        if c["id"] == class_id:
            return c.get("code") or c.get("name")
    return "No class"


def _cards(deck_name=None):
    """All (front, back) pairs, optionally only from decks whose name matches."""
    pairs = []
    for d in DATA.get("decks", []):
        if deck_name and deck_name.lower() not in d.get("title", "").lower():
            continue
        for c in d.get("cards", []):
            if c.get("f") and c.get("b") and c.get("type") != "cloze":
                pairs.append((c["f"], c["b"]))
    for n in DATA.get("notes", []):
        if deck_name and deck_name.lower() not in (n.get("title") or "").lower():
            continue
        for b in n.get("blocks", []):
            for line in b.get("text", "").split("\n"):
                if "::" in line:
                    front, back = line.split("::", 1)
                    if front.strip() and back.strip():
                        pairs.append((front.strip(), back.strip()))
    return pairs


def _close_enough(given, expected):
    a, b = given.strip().lower(), expected.strip().lower()
    return a == b or difflib.SequenceMatcher(None, a, b).ratio() >= 0.8


# ---------------------------------------------------------------- overview
def stats():
    """A quick overview of everything in the app."""
    cards = sum(len(d.get("cards", [])) for d in DATA.get("decks", []))
    open_tasks = [t for t in DATA.get("tasks", []) if not t.get("done")]
    focus = sum(x.get("m", 0) for x in DATA.get("timer", {}).get("log", []))
    print("📊 Your Common Room")
    print(f"  Classes      {len(DATA.get('classes', []))}")
    print(f"  Notes        {len(DATA.get('notes', []))}")
    print(f"  Flashcards   {cards} in {len(DATA.get('decks', []))} decks")
    print(f"  Open tasks   {len(open_tasks)}")
    print(f"  Focus time   {focus // 60} h {focus % 60} min in total")
    print()
    per_class = Counter(n.get("classId") for n in DATA.get("notes", []))
    if per_class:
        print("Notes per class:")
        top = max(per_class.values())
        for cid, count in per_class.most_common():
            print(f"  {_class_name(cid):<10} {_bar(count, top, 16)} {count}")


def focus_report(days=7):
    """Bar chart of focus minutes for the last few days."""
    log = DATA.get("timer", {}).get("log", [])
    today = date.today()
    rows = []
    for i in range(days - 1, -1, -1):
        d = (today - timedelta(days=i)).isoformat()
        rows.append((d, sum(x.get("m", 0) for x in log if x.get("d") == d)))
    top = max((m for _, m in rows), default=0)
    print(f"⏳ Focus over the last {days} days")
    for d, m in rows:
        label = datetime.fromisoformat(d).strftime("%a %d")
        print(f"  {label}  {_bar(m, top)} {m} min")
    streak = 0
    for d, m in reversed(rows):
        if m == 0:
            break
        streak += 1
    print(f"\n  Total {sum(m for _, m in rows)} min · current streak {streak} day(s)")


def tasks(show_all=False):
    """List open tasks, soonest first."""
    items = [t for t in DATA.get("tasks", []) if show_all or not t.get("done")]
    items.sort(key=lambda t: t.get("due") or "9999")
    if not items:
        print("Nothing to do. Enjoy it 🌿")
    for t in items:
        due = t.get("due") or "no date"
        subs = t.get("subs") or []
        done = sum(1 for s in subs if s.get("done"))
        extra = f"  [{done}/{len(subs)} subtasks]" if subs else ""
        print(f"  {'✓' if t.get('done') else '○'} {t['title']:<32} {due}{extra}")


# ---------------------------------------------------------------- quiz
class Quiz:
    """An interactive quiz: start with quiz(), reply with answer('...')."""

    def __init__(self, pairs, n):
        self.items = random.sample(pairs, min(n, len(pairs)))
        self.i = 0
        self.right = 0
        self.missed = []

    def ask(self):
        if self.i >= len(self.items):
            return self.finish()
        front, _ = self.items[self.i]
        print(f"\nQ{self.i + 1}/{len(self.items)}:  {front}")
        print("   reply with  answer('...')   or  skip()")

    def check(self, given):
        front, back = self.items[self.i]
        if _close_enough(given, back):
            self.right += 1
            print("✅ Correct!" + ("" if given.strip().lower() == back.lower() else f"  (exact: {back})"))
        else:
            self.missed.append((front, back))
            print(f"❌ Not quite. The answer is: {back}")
        self.i += 1
        self.ask()

    def finish(self):
        total = len(self.items)
        pct = round(self.right / total * 100) if total else 0
        print(f"\n🏁 Finished: {self.right}/{total} ({pct}%)  {_bar(self.right, total, 20)}")
        if self.missed:
            print("Review these:")
            for f, b in self.missed:
                print(f"  • {f}  →  {b}")
        global _quiz
        _quiz = None


_quiz = None


def quiz(deck=None, n=5):
    """Start a quiz. deck = part of a deck or note name, n = how many questions."""
    global _quiz
    pairs = _cards(deck)
    if not pairs:
        print("No cards found. Make flashcards, or write  term :: meaning  lines in a note.")
        return
    _quiz = Quiz(pairs, n)
    print(f"🧠 Quiz time! {len(_quiz.items)} questions" + (f" from '{deck}'" if deck else ""))
    _quiz.ask()


def answer(text):
    """Answer the current quiz question."""
    if not _quiz:
        print("No quiz running. Start one with  quiz()")
        return
    _quiz.check(str(text))


def skip():
    """Skip the current quiz question."""
    if _quiz:
        answer("")


# ---------------------------------------------------------------- grades
def grade(scores):
    """Weighted grade. Example: grade({'essay': (68, 40), 'exam': (74, 60)})
    Each value is (mark out of 100, weight in %)."""
    total_w = sum(w for _, w in scores.values())
    if total_w == 0:
        print("Add some weights first.")
        return
    result = sum(m * w for m, w in scores.values()) / total_w
    for name, (m, w) in scores.items():
        print(f"  {name:<14} {m:>5.1f}%  × {w:>3}%   {_bar(m, 100, 16)}")
    print(f"\n  Weighted average: {result:.1f}%  (based on {total_w}% of the module)")
    return round(result, 1)


def need(target, done_mark, done_weight):
    """What you need on the rest of a module.
    Example: need(70, 62, 40) -> you got 62% on 40% of it so far."""
    left = 100 - done_weight
    if left <= 0:
        print("That part is already complete.")
        return
    required = (target * 100 - done_mark * done_weight) / left
    if required <= 0:
        print(f"🎉 You've already secured {target}%!")
    elif required > 100:
        print(f"Reaching {target}% would need {required:.1f}%, which isn't possible. Aim for the next band.")
    else:
        print(f"You need {required:.1f}% on the remaining {left}% to finish on {target}%.")
    return round(required, 1)


# ---------------------------------------------------------------- notes
def words(note_title, top=10):
    """Most-used words in a note: a quick way to spot its key ideas."""
    for n in DATA.get("notes", []):
        if note_title.lower() in (n.get("title") or "").lower():
            text = " ".join(b.get("text", "") for b in n.get("blocks", []))
            tokens = [w.strip(".,;:!?()[]*_=\"'").lower() for w in text.split()]
            counts = Counter(w for w in tokens if len(w) > 2 and w not in STOP)
            if not counts:
                print("That note is empty.")
                return
            peak = counts.most_common(1)[0][1]
            print(f"🔤 Key words in '{n.get('title')}'")
            for w, c in counts.most_common(top):
                print(f"  {w:<16} {_bar(c, peak, 18)} {c}")
            return
    print(f"No note matching '{note_title}'.")


# ---------------------------------------------------------------- planning
def plan(goal, exam_date, topics, rest_days=("Sun",)):
    """Spread topics over the days until an exam.
    Example: plan('IT exam', '2027-01-15', ['Hardware', 'Networks', 'Excel'])"""
    end = date.fromisoformat(exam_date)
    days = []
    d = date.today()
    while d < end:
        if d.strftime("%a") not in rest_days:
            days.append(d)
        d += timedelta(days=1)
    if not days:
        print("No study days left before that date.")
        return
    schedule = [(days[int(i * len(days) / len(topics))], t) for i, t in enumerate(topics)]
    print(f"🗓️  {goal}: {len(topics)} topics over {len(days)} study days")
    for d, t in schedule:
        print(f"  {d.strftime('%a %d %b')}   {t}")
    _pending.append({"op": "plan", "title": goal, "end": exam_date,
                     "steps": [{"text": t, "date": d.isoformat()} for d, t in schedule]})
    print("\nSaved to Study plans ✨")


# ---------------------------------------------------------------- changes to the app
def add_card(deck, front, back):
    """Add a flashcard to a deck (created if it doesn't exist)."""
    _pending.append({"op": "card", "deck": deck, "f": front, "b": back})
    print(f"🃏 Added to '{deck}': {front} → {back}")


def add_task(title, due=None):
    """Add a task. due like '2027-01-10', 'today' or 'tomorrow'."""
    if due == "today":
        due = date.today().isoformat()
    elif due == "tomorrow":
        due = (date.today() + timedelta(days=1)).isoformat()
    _pending.append({"op": "task", "title": title, "due": due or ""})
    print(f"✅ Task added: {title}" + (f" (due {due})" if due else ""))


def focus(minutes=25):
    """Start a focus session on the app's timer."""
    _pending.append({"op": "focus", "m": int(minutes)})
    print(f"⏳ Starting a {minutes}-minute focus session. Good luck!")


def help():  # noqa: A001 - friendly name for students
    print("""🐍 study_buddy commands
  stats()                          overview of your app
  focus_report(7)                  focus minutes chart
  tasks()                          your open tasks
  quiz('deck name', 5)             start a quiz, then answer('...')
  skip()                           skip a quiz question
  words('note title')              key words in a note
  grade({'essay': (68, 40), 'exam': (74, 60)})
  need(70, 62, 40)                 mark needed on the rest
  plan('Goal', '2027-01-15', ['Topic 1', 'Topic 2'])
  add_card('Deck', 'front', 'back')
  add_task('Read chapter 3', 'tomorrow')
  focus(25)                        start the timer
Plain Python works too:  2 ** 10,  [x*x for x in range(5)]""")
