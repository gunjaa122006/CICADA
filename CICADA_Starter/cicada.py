"""Offline, synthetic classroom demonstration. No OS monitoring or commands."""
from statistics import median

NORMAL = {"backup": [9, 10, 11] * 10, "editor": [1, 2, 3] * 10}
# IDs, minute, application, activity count, simulated source warning
EVENTS = [("A",0,"backup",18,False), ("B",1,"editor",9,False),
          ("C",2,"editor",9,False), ("D",3,"editor",0,True)]

def review(events=EVENTS, personal=True, busy=False):
    cards = []
    for ident, minute, app, count, urgent in events:
        history = NORMAL.get(app, [])
        limit = 3 * max(1, median(history)) if personal and len(history)>=30 else 15
        if not urgent and count < limit:
            continue
        previous = next((c for c in reversed(cards) if c["app"] == app), None)
        if previous and not urgent and not previous["urgent"] and 0 <= minute-previous["start"] < 5:
            previous["ids"].append(ident)
            continue
        reason = "Simulated urgent source warning" if urgent else f"Unusual count {count}, threshold {limit:g}"
        cards.append(dict(app=app, start=minute, ids=[ident], urgent=urgent,
                          reason=reason, detail="" if busy else "Review the source. Activity alone cannot confirm infection."))
    return cards

def answer(query):
    query = query.lower().strip()
    if query in ("review", "busy", "fixed"):
        return "\n".join(f"{c['app']} [{','.join(c['ids'])}] {c['reason']}. {c['detail']}"
                         for c in review(personal=query!="fixed", busy=query=="busy"))
    if query == "explain":
        return "Backup median 10 gives threshold 30. Editor median 2 gives 6. Fixed uses 15. Urgent D always appears."
    return "Available commands: review, fixed, busy, explain, quit"

if __name__ == "__main__":
    print("CICADA | Synthetic data only | No live protection")
    print(answer("help"))
    while True:
        try:
            q = input("> ").strip().lower()
        except (EOFError,KeyboardInterrupt):
            break
        if q == "quit":
            break
        print(answer(q))
