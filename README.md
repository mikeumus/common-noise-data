# Common Noise: the data

Every minute recorded by the first [Common Noise](https://github.com/mikeumus/common-noise) node, posted about every five minutes, exactly as it was saved.

> **One node so far:** a Flipper Zero, started on 27 December 2026 (UTC). There are no results, and nobody has looked for any yet.

## Get it

| What | Where |
|---|---|
| The newest posted minute | [`latest.json`](https://raw.githubusercontent.com/mikeumus/common-noise-data/main/latest.json) |
| One hour | `nodes/ID/YYYY-MM-DD/HH.jsonl`, in UTC |
| Everything | `git clone https://github.com/mikeumus/common-noise-data` |

GitHub can show a copy up to about five minutes old, so expect a delay of up to 10 minutes. A gap means the node was off or unplugged.

## What a line holds

Each line is one minute: 60 counts of ones in 200 hardware random bits, 60 counts from a public formula as a control, and the radio noise the device heard, in dBm. From 27 December 2026, 06:14 UTC, `raw` also holds the bits themselves, in base64. [Every field is explained here](https://github.com/mikeumus/common-noise#the-record).

## Check it

```sh
python3 check.py
```

Every line contains the SHA-256 of the line before it. The checker follows that chain, recomputes the control numbers and compares the raw bits with the counts. The chain shows damage and careless edits. The history of this repository adds a public copy that is hard to change unnoticed.

## Before you analyse it

- **Looking for an effect?** Write down and publish your rule first. In enough random data, something always looks special.
- **Radio noise is ordinary.** It rises and falls with nearby electronics, weather and transmitters.
- **It's one device in one place.** That is enough to test the plumbing, and not much else.

## Licence

The data is [CC0](LICENSE.md): use it for anything, without asking. The two small programs are MIT.
