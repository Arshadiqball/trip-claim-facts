# trip-claim-facts

Travelers starting a travel-insurance claim from tickets they kept.

The fare and the date are on the tickets. No statute.

The script is the gate. Claude drafts. The script accepts or rejects. Nothing is sent.

## Install

```bash
npx skills add Arshadiqball/trip-claim-facts
```

Manual:

```bash
cp -r skills/trip-claim-facts ~/.claude/skills/trip-claim-facts
```

## Command

```bash
python skills/trip-claim-facts/scripts/check.py check skills/trip-claim-facts/examples/input.json
```

## Test

```bash
python -m unittest discover -s tests -v
```

Python 3.11 or newer. The standard library is enough.

## What it does not do

It does not send, post, submit, or log into an account. The last step is a question: ship it, or change it?
