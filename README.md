# Ranked Ballot Audit

Trace instant-runoff counting for conference ballots, including exhausted votes and elimination ties.

![Sample run from Ranked Ballot Audit](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Use unique candidate names and ranked lists with no duplicates. If the lowest count is tied, the later candidate in the supplied candidate list is eliminated. Empty ballots count as exhausted.

Each round includes the votes needed for a strict majority of the non-exhausted ballots. When a tie decides the elimination, `eliminationTie` lists the tied candidates in the original candidate order.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.
