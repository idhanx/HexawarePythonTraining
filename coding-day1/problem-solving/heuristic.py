def find_learner(ids, target, limit=2):
    recent = ids[-limit:] if limit > 0 else []
    for eid in reversed(recent):
        if eid == target:
            return "Found in recent records"

    # Complete fallback: older records
    older = ids[:-limit] if limit > 0 else ids
    for eid in reversed(older):
        if eid == target:
            return "Found in older records"
    return "Not found"


if __name__ == "__main__":
    ids = [101, 102, 103, 104, 105]
    print(find_learner(ids, 105))
    print(find_learner(ids, 102))
    print(find_learner(ids, 999))
