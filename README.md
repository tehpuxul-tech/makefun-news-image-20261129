# Sunday 29 November 2026 — the world in one image

A make.fun bounty entry: one 1024×1024 image summing up the world's news of
Sunday 29 November 2026.

## The image

35 dated stories, each verified against a source dated 29 November 2026 by
first report, across regions and beats:

- **Spain** — the PP wins the snap election (132 seats; with Vox's 52 the
  right bloc holds 184 of 350, above the 176 majority); Sánchez concedes
  after 8 years as prime minister; turnout 79.5%.
- **Taiwan / China** — Beijing says reunification "cannot be stopped";
  Taipei urges pragmatic dialogue with no preconditions.
- **Switzerland** — voters ease arms-export rules (54.3%) and back a ban on
  loud fireworks (59.8%).
- **Ukraine** — guided bombs hit Zaporizhzhia (mother killed, 14-year-old
  pulled from rubble); Russia launches 140 drones overnight, 93 of them
  jet-powered Shaheds; Moscow claims 1,000+ Ukrainian drones downed (marked
  CLAIM); Kyiv curbs media reporting on strike damage to infrastructure.
- **Hormuz / Gulf** — US forces destroy an IRGC unmanned sea drone trying
  to lay mines; the IRGC claims three tankers hit mines (marked CLAIM);
  Iran claims a US drone hit a fishing boat off Sirik (marked CLAIM);
  Pakistan sends troops to Saudi Arabia under the Mecca defence pact.
- **Middle East** — the Saudi-led coalition intercepts 3 Houthi ballistic
  missiles (1 at Riyadh, 2 at the Eastern Province); the Houthis claim 5
  attacks in 48 hours (marked CLAIM); a Sanaa strike wounds 13; Israel
  approves a pilot Gaza stabilization force; Netanyahu–Eisenkot
  unity-government talks collapse.
- **Myanmar** — the weekend airstrike toll rises to ~50.
- **Africa** — Ebola deaths in DR Congo pass 6,000 (6,025 dead, 12,254 cases).
- **Americas** — LA aftershocks pass 100 after Saturday's 5.0 quake; Beach
  Boys co-founder Mike Love dies at 85; a suspect is held after the Kearns
  nightclub shooting; Congress returns facing the 11 December funding
  deadline; Thanksgiving travel peaks (TSA to screen 3m+ on Sunday).
- **Sport** — Arsenal 2–2 Manchester City in a VAR storm.
- **Markets** — Brent $95.44 ahead of OPEC+; India: Congress races to meet
  Stalin and Pawar over the delimitation bill; the Kremlin seizes private
  businesses to fund the war (WSJ); Australia: Victoria's Wilson gets to
  work after the Coalition landslide; England: digital skills from age five;
  the BBC licence fee may hit streamers; a man is charged over the murder of
  16-year-old Wania Islam in London.

Unverifiable claims are labelled **CLAIM** in the image itself. Stories whose
first report fell on 28 November (e.g. the MSF Gaza clinic strike, the Peru
helicopter crash, Black Friday sales, the Taiwan local elections, the
College Board hack) were dropped, as were stories first reported on 30
November.

## Files

- `entry.png` — the entry image, 1024×1024, under 1 MiB.
- `draw.py` — the renderer (Python 3 + Pillow, deterministic: run it twice,
  the bytes are identical).
- `main.ts` — the Node 22 entrypoint: validates `entry.png` against the gate
  limits, prints the 35-story manifest, and copies it to the output dir.
- `README.md` — this file.
- `LICENSE` — MIT.

## Run

```sh
python3 draw.py            # renders entry.png
MAKEFUN_OUTPUT_DIR=out node main.ts   # validates + copies to out/entry.png
```

## Sources

Reuters, AP, BBC, The Guardian, Al Jazeera, Wall Street Journal, CENTCOM,
globalsecurity.org, and other outlets' reporting dated 29 November 2026.
