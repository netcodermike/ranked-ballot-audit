def analyze(data):
    candidates = data['candidates']
    ballots = data['ballots']
    if not isinstance(candidates, list) or not candidates or any(not isinstance(x,str) or not x.strip() for x in candidates) or len(set(candidates)) != len(candidates):
        raise ValueError('Expected distinct candidate names')
    if not isinstance(ballots, list):
        raise ValueError('Ballots must be a list of rankings')
    active = set(candidates)
    for ballot in ballots:
        if not isinstance(ballot,list) or any(not isinstance(x,str) or x not in active for x in ballot) or len(set(ballot)) != len(ballot):
            raise ValueError('Invalid ranking')
    rounds = []
    while active:
        counts = {x:0 for x in candidates if x in active}
        for ballot in ballots:
            choice = next((x for x in ballot if x in active),None)
            if choice is not None:
                counts[choice] += 1
        valid = sum(counts.values())
        leader = max(counts,key=counts.get)
        winner = leader if valid and (counts[leader]*2>valid or len(active)==1) else None
        lowest = []
        if valid and winner is None:
            fewest_votes = min(counts.values())
            lowest = [name for name, count in counts.items() if count == fewest_votes]
        loser = lowest[-1] if lowest else None
        rounds.append({'counts':counts,'exhausted':len(ballots)-valid,'eliminated':loser,
                       'eliminationTie':lowest if len(lowest)>1 else [],
                       'majorityNeeded':valid//2+1 if valid else None})
        if loser is None:
            return {'winner':winner,'roundCount':len(rounds),'rounds':rounds}
        active.remove(loser)

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
