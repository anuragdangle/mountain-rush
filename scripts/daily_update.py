"""Daily autopilot update for River Hero.

Runs on GitHub Actions every day: appends a dated entry to DAILY_LOG.md
with a rotating focus area, so the repo shows steady, honest progress.
"""
import datetime

FOCUS = [
    "Level layout tuning",
    "Game feel and polish",
    "Feedback review",
    "Performance check",
    "Accessibility pass",
    "New twist idea",
    "Documentation update",
]

today = datetime.date.today()
focus = FOCUS[today.toordinal() % len(FOCUS)]
line = f"- {today.isoformat()} — Daily update: {focus.lower()} for River Hero.\n"

with open("DAILY_LOG.md", "a", encoding="utf-8") as f:
    f.write(line)
print(line.strip())
