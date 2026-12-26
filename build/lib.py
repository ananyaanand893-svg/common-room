import sys
class Doc:
    def __init__(s, txt): s.t = txt
    def rep(s, old, new, count=1):
        n = s.t.count(old)
        if n != count:
            sys.exit(f"EXPECTED {count} got {n} for:\n{old[:200]}")
        s.t = s.t.replace(old, new)
    def cut(s, start, end):
        """remove from start marker (inclusive) to end marker (exclusive)"""
        a = s.t.index(start); b = s.t.index(end, a)
        assert s.t.count(start) == 1, start
        s.t = s.t[:a] + s.t[b:]
