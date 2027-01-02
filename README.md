# River Hero

A browser game built by **Anurag Dangle** — Data cum AI Engineer (Databricks Certified, 3x Azure Certified; PySpark, SQL, Python, Azure Data Factory).

**Play:** https://striped-caribou-32.beacon.host/ (pilot link)

## What this is

River Hero is a game: a 10-level browser platformer where the hero — a cartoon version of me from my own photo — hops across river rocks, collects gems, and beats the sunset. After the 10-level campaign, endless "twist" levels unlock (Moon Gravity, Crab Patrol, Paraglider Glide, and more).

This pilot is the first step toward a full-fledged endless runner for iOS and Android, in the style of Subway Surfers / Temple Run.

## Why a data/AI engineer is building a game

- **Product thinking:** shipping something real users can play, then iterating from feedback.
- **Data:** level completion, playtime and retention are the metrics that decide what changes next — the same measure-then-improve loop I use in data engineering.
- **AI-assisted development:** the hero artwork and parts of the build were created with AI tools, reviewed and integrated by me.
- **Daily iteration:** this repo changes every day — a new level tweak, feature, or polish commit — tracked in [CHANGELOG.md](CHANGELOG.md).

## Tech

- Single-file HTML/CSS/JavaScript game (canvas), no build step
- Touch + keyboard controls, mobile-first
- Static hosting; AdSense-ready site structure (About, How to Play, Level Guide, FAQ, Privacy, Terms)

## Levels

1. Rocky Crossing
2. Bouncy Moss Rocks
3. Crab Patrol
4. Paraglider Glide
5. Moon Gravity
6. Drifting Rocks
7. Rising River
8. Night Crossing
9. Mountain Wind
10. Beat the Sunset
11. Endless twist mode

## Roadmap

- [x] Pilot: 10 levels + endless twists, playable in browser
- [ ] Own domain + Google AdSense / H5 Games Ads
- [x] Player stats on-device (attempts, completions, best time, gems per level)
- [ ] Player analytics (completion rate per level, retention)
- [ ] Endless runner prototype (3-lane, swipe controls)
- [ ] iOS / Android release with AdMob

## Security

See [SECURITY.md](SECURITY.md). No secrets, tokens, or personal data are stored in this repository.
