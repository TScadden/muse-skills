# Muse Skills Library

A collection of ready-to-install skills for **Muse**, Meta's personal AI
agent. Each skill is a folder under `skills/` containing a `SKILL.md`
playbook; some also carry a small tool script. These skills were built and
battle-tested in real daily use, then sanitized for sharing: every personal
detail has been replaced with a placeholder, so nothing about the original
owner travels with the library.

## Hand this repo to your Muse

Send your Muse this repo's link with this message:

> Set up the Muse skills from this repo for me. Read `SETUP.md` and
> `catalog.json` first, then walk me through the whole setup step by step:
> show me the skills, let me pick, install them, ask me for any placeholder
> values, set up the tools, and verify each one works. Then set up the
> daily auto-update from Step 8 of `SETUP.md`, so my skills keep
> themselves current.

That is all a person has to do. `SETUP.md` contains the complete
walkthrough written for the Muse agent itself.

**Staying current:** with Step 8 set up, your Muse checks this repo
daily. Updates to skills you already have are installed automatically —
you just get a short note naming what changed. Brand-new skills are
offered to you once, and a no is remembered. When nothing has changed,
you hear nothing.

## The skills

| Skill | What it does | Type | Setup |
| --- | --- | --- | --- |
| antigravity-bridge | Delegate work to Google Antigravity on your always-on PC over SSH | Playbook | Capability check first, then the bridge scripts |
| geo-sleuth | Geolocate a photo with tool-verified reasoning and an evidence trail | Tool | Its doctor script |
| gods-eye | Live flights, weather, quakes, fires, launches, cameras, drive time for any point | Tool | venv + your home coordinates |
| espn-fantasy | Read an ESPN fantasy hockey league's JSON: standings, rosters, points race, activity | Tool | venv + your league's values |
| drug-info | FDA drug labels, NDC details, and recalls via openFDA. Reference only | Tool | None |
| nasa-eonet | Live natural events worldwide (storms, wildfires, volcanoes, quakes) via NASA's free EONET API, no key | Tool | None |
| vid-assembly | Turn a one-line brief about any topic into a fully narrated archival short film from public-domain footage | Playbook | None |
| wordle-fortune | The next week of NYT Wordle answers (or any date's) from the game's own date endpoint, which serves answers about six weeks early | Tool | None |
| storage-cleanup | Free disk space by clearing regenerable caches and stale duplicate tool installs, measuring before and after | Playbook | None |
| car-sound-diagnosis | Diagnose a car fault from a sound recording: measured analysis, ranked faults, synced 3D model | Playbook | None |
| github-topic-memory | Keep long-term memory in a private GitHub repo, one file per topic, with a slim local index and safety core | Playbook | Your GitHub username + a repo name |
| people-search-scrub | Remove your number from people-search sites and data brokers, site by site | Playbook | Your details, kept private |
| blender-modeling | Model stylized game assets in Blender: reference-driven, proportion-first, gated QC | Playbook | Blender 4.x |
| build-wiring-readback-audit | Prove an app screen's controls are wired and its saves landed before calling it done | Playbook | None |
| design-system-audit | Audit screens against the project's own measured design tokens and standards | Playbook | Fill in project values |
| file-delivery | Deliver files whole: attach the file, state its size, unique names, verify | Playbook | None |
| limited-download-guard | Spend limited export downloads wisely: verify on disk before any retry | Playbook | None |
| long-work-status-checkpoints | Result-first status checkpoints for long or delegated work | Playbook | None |
| reference-video-first | Watch the actual reference video and spec its format before building | Playbook | None |
| verify-summaries | Check delegated summaries against the full source before reporting | Playbook | None |
| subagent-teams | Split big tasks across subagents and role-based teams under one coordinator | Playbook | None |
| self-improvement-loop | Learn from every mistake, scout better tools, calibrate, and keep rules clean | Playbook | None |
| stageshow | Build faux product UI stills and animated cursor demos that read as a real product | Tool | Node 20.19+, npm install |
| motion-design | Motion principles for UI: timing, easing, choreography, personality | Playbook | None |
| gsap-core | Official GSAP core animation guidance | Playbook | None |
| gsap-frameworks | GSAP with Vue, Svelte, and other frameworks | Playbook | None |
| gsap-performance | GSAP performance rules | Playbook | None |
| gsap-plugins | GSAP plugins guidance | Playbook | None |
| gsap-react | GSAP with React | Playbook | None |
| gsap-scrolltrigger | GSAP ScrollTrigger guidance | Playbook | None |
| gsap-timeline | GSAP Timeline guidance | Playbook | None |
| gsap-utils | GSAP utility helpers | Playbook | None |
| design-dna | Turn reference designs into measured token profiles, then generate | Tool | npm install in its scripts/ |
| genjutsu | Creative coding suite: cast, paint, bunshin, plus web modules | Playbook | None |
| real-sfx | Sound-design motion video with real recordings on the exact frame | Tool | Python + FFmpeg; setup.py check |
| sound-design-pass | Wrapper over real-sfx with owner guardrails for edited video | Playbook | The real-sfx skill |

Machine-readable details, including every placeholder to ask about, are in
`catalog.json`.

## Privacy

Everything in this repo is generic. Names, contact details, account and
league identifiers, home coordinates, and proprietary design values were
removed or replaced with placeholders before anything was added. The rules
used are written down in `PRIVACY_AND_SANITIZATION.md`. If you find anything
that looks like a real person's information, treat it as a bug and tell the
repo owner.

## Layout

- `skills/<name>/SKILL.md` — the playbook Muse loads
- `skills/<name>/*.py`, `requirements.txt`, `data/` — tool files where a
  skill has them
- `SETUP.md` — the step-by-step install walkthrough for a Muse agent
- `catalog.json` — the same catalog in machine-readable form
- `CONTRIBUTING.md` — how skills get added (and sanitized) over time

## Credits

`geo-sleuth` is a third-party open-source skill (upstream:
Oldcircle/geo-sleuth), included as installed. `gods-eye` was inspired by
bilawalsidhu/gods-eye-view (MIT). Everything else is original work shared
for other Muse users.
| blender | Headless bpy scripting done right: data API over operators, join discipline, numeric render verification (third-party, MartinRapcan, MIT; scripts target Blender 5.x) | Blender 5.x |
| blender-image-to-3d | Gated image-to-3D game-asset pipeline with measured silhouette gates, validation and export roundtrip checks (third-party, Majid Manzarpour, MIT) | Blender 4.2+, Pillow |
