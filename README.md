# Common Noise: the data

Every minute recorded by the first [Common Noise](https://github.com/mikeumus/common-noise) nodes, exactly as it was saved.

> **Two devices so far,** both started on 27 December 2026 (UTC) and run by the same person in one place. There are no results, and nobody has looked for any yet.

| Node | Device | Radio noise | Posted |
|---|---|---|---|
| `cn-7ee14923` | Flipper Zero | Yes | About every 5 minutes |
| `cn-995f4926` | The same Flipper Zero, when it counts away from the computer | Yes | After it is connected again |
| `cn-63f969ed` | A small Linux computer with a hardware generator | No | About once an hour |

## Get it

| What | Where |
|---|---|
| The newest posted minute | [`latest.json`](https://raw.githubusercontent.com/mikeumus/common-noise-data/main/latest.json) |
| The newest minute from one node | `nodes/ID/latest.json` |
| One hour | `nodes/ID/YYYY-MM-DD/HH.jsonl`, in UTC |
| Everything | `git clone https://github.com/mikeumus/common-noise-data` |

GitHub can show a copy up to about five minutes old, so expect up to 10 minutes on top of the times above. A gap means the node was off or unplugged.

**About the card data:** the Flipper keeps its own time when it's alone, so its seconds are corrected afterwards. `clock` says how: `bracketed` was checked against a computer before and after, and `one-sided` only once, so it can be a second or more out. It doesn't count in [the first study](https://github.com/mikeumus/common-noise/blob/main/studies/shared-days/README.md), which uses live recording only.

## What a line holds

Each line is one minute: 60 counts of ones in 200 hardware random bits, 60 counts from a public formula as a control, and, if the node has a radio, the noise it heard, in dBm. `raw` also holds the bits themselves, in base64. The Flipper's first 16 minutes don't have it. [Every field is explained here](https://github.com/mikeumus/common-noise#the-record).

## Check it

```sh
python3 check.py
```

Every line contains the SHA-256 of the line before it. The checker follows that chain, recomputes the control numbers and compares the raw bits with the counts. The chain shows damage and careless edits. The history of this repository adds a public copy that is hard to change unnoticed.

## Before you analyse it

- **Looking for an effect?** Write down and publish your rule first. In enough random data, something always looks special.
- **Radio noise is ordinary.** It rises and falls with nearby electronics, weather and transmitters.
- **It's two devices in one place.** They share power, temperature and radio surroundings, so they could agree for ordinary reasons.

## Licence

The data is [CC0](LICENSE.md): use it for anything, without asking. The two small programs are MIT.
