from pathlib import Path

ENTRY = "My New Year's resolution was to be more productive, so I booked a 'do nothing' meeting at 2pm and spent it reorganizing my desk, calling it 'strategic rest.'"

assert 130 <= len(ENTRY) <= 158, "entry must be 130-158 characters"
assert not ENTRY.endswith("\n"), "entry must not end with a newline"

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(ENTRY, encoding="utf-8")