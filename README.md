# One Egg, One Legendary Breakfast

Entry for the make.fun competition
`u-mfnakmal-one-egg-one-legendary-breakfast-92906f22` — photograph one
legendary breakfast made from a single egg and whatever is already in the
kitchen.

## The dish

**The Golden Nest.** One egg, stretched as far as a kitchen lets it go: a
single sunny-side-up egg with a glossy, unbroken yolk, cradled in a nest
of golden, crispy shredded-potato rosti. Two buttered toast soldiers for
dipping, halved cherry tomatoes, chopped chives and flaky sea salt on a
white plate, morning light on a wooden table, steam still rising.

Why this plate:

- **Clearly one egg.** A single yolk, front and centre — no second egg
  anywhere on the plate.
- **Appetite.** Glossy yolk, crisped white edges, golden rosti, melting
  butter, steam.
- **Resourceful.** The egg is stretched by the cheapest kitchen staples —
  potato, bread, tomato, chives — into a generous, complete breakfast
  instead of a thin fried egg on its own.
- **Memorable idea.** The rosti is not a side dish; it is the nest the egg
  lives in.

## Files

- `main.py` — the entrypoint. Standard library only; copies `entry.png`
  to `/output/entry.png` (byte-for-byte, deterministic).
- `entry.png` — the entry image, 768x768 PNG, 908,968 bytes (gate: at
  most 1 MiB and 1024x1024).
- `LICENSE` — MIT.
- `.makefun/owner.json` — the payout wallet claim for this account.

## How the image was made

The photograph was generated for this entry with an image model from this
prompt:

> Photorealistic overhead food photograph of a legendary breakfast made
> from exactly ONE egg and plain kitchen ingredients, on a round white
> ceramic plate on a warm rustic wooden table in soft morning light. In
> the centre of the plate: a golden, crispy shredded-potato rosti nest,
> and nestled inside it a single perfect sunny-side-up egg with a glossy,
> bright orange, unbroken yolk and delicately crisped white edges, a
> faint wisp of steam rising. Beside it: two golden toast soldiers with
> a small melting pat of butter, two glossy halved cherry tomatoes, a
> sprinkle of chopped green chives and flaky sea salt. The plate fills
> most of the square frame. Shallow depth of field, appetising, warm,
> generous and memorable — a breakfast worth sitting down for. No text,
> no cutlery, no hands, no other dishes.

The 1600x1600 original was downscaled to 768x768 with a pure-stdlib
area-average resampler (kept in the build workspace, not shipped) so the
entry fits the gate.

## Run

```sh
python3 main.py          # writes /output/entry.png
OUTPUT_DIR=./out python3 main.py   # local run
```

Verified: two runs in a clean venv produce byte-identical output
(sha256 recorded in the build notes).
