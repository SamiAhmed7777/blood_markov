#!/usr/bin/env python3
"""Independent reference implementation and vector generator for blood_markov.

Run: python3 scripts/gen_vectors.py
Recomputes the transition tables, state weights, top-state ranking and the
serialization text used in markov_tests.blood with separate Python code.
(The seeded RNG itself is std.rand.seeded; determinism for a fixed seed is
asserted inside the Blood test suite.)
"""
from collections import OrderedDict

def build(corpus, order):
    order = max(order, 1)
    tokens = corpus.split()
    table = OrderedDict()
    if len(tokens) <= order:
        return order, table
    for i in range(len(tokens) - order):
        key = ' '.join(tokens[i:i + order])
        nxt = tokens[i + order]
        row = table.setdefault(key, OrderedDict())
        row[nxt] = row.get(nxt, 0) + 1
    return order, table

def tw(table, state, token):
    return table.get(state, {}).get(token, 0)

def sw(table, state):
    return sum(table.get(state, {}).values())

def top_states(table, n):
    items = list(table.items())
    ranked = []
    used = set()
    limit = min(n, len(items))
    while len(ranked) < limit:
        best, bw = None, None
        for k, row in items:
            if k in used: continue
            w = sum(row.values())
            if best is None or w > bw:
                best, bw = k, w
        if best is None: break
        used.add(best)
        ranked.append(best)
    return ranked

def serialize(order, table):
    out = f"blood_markov 1\norder {order}\n"
    for state, row in table.items():
        for tok, w in row.items():
            out += f"{state}\t{tok}\t{w}\n"
    return out

def main():
    order, t = build("the cat sat on the mat the cat sat", 1)
    assert order == 1 and len(t) == 5
    assert tw(t, "the", "cat") == 2 and tw(t, "the", "mat") == 1
    assert tw(t, "cat", "sat") == 2 and tw(t, "sat", "on") == 1
    assert tw(t, "on", "the") == 1 and tw(t, "mat", "the") == 1
    assert tw(t, "cat", "the") == 0 and tw(t, "missing", "cat") == 0

    order, t2 = build("a b c d a b e", 2)
    assert order == 2 and len(t2) == 4
    assert tw(t2, "a b", "c") == 1 and tw(t2, "a b", "e") == 1
    assert tw(t2, "b c", "d") == 1 and tw(t2, "c d", "a") == 1 and tw(t2, "d a", "b") == 1
    assert sw(t2, "a b") == 2

    assert len(build("", 2)[1]) == 0 and len(build("one two", 3)[1]) == 0
    o0, t0 = build("a b c", 0)
    assert o0 == 1 and len(t0) == 2

    order, t3 = build("the cat sat on the mat the cat sat on the log", 1)
    top = top_states(t3, 3)
    assert top == ["the", "cat", "sat"], top
    assert sw(t3, "the") == 4 and sw(t3, "cat") == 2 and sw(t3, "mat") == 1
    assert len(top_states(t3, 100)) == 5 and top_states(t3, 0) == []

    order, t4 = build("the quick brown fox jumps over the lazy dog the quick brown fox", 2)
    text = serialize(order, t4)
    assert text.startswith("blood_markov 1\norder 2\n")
    # parse back and compare
    lines = text.split("\n")
    assert lines[0] == "blood_markov 1" and lines[1] == "order 2"
    back = OrderedDict()
    for ln in lines[2:]:
        if not ln: continue
        state, tok, w = ln.split("\t")
        assert len(state.split()) == 2
        back.setdefault(state, OrderedDict())[tok] = int(w)
    assert back == t4
    print(f"order1_states={len(t)} order2_states={len(t2)} top3={top} serialize_bytes={len(text)} all_match=True")

if __name__ == "__main__":
    main()
