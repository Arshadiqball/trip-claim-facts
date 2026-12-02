---
name: trip-claim-facts
description: "Checks a travel-insurance note against the tickets. Use when writing a trip cancellation or delay claim."
license: MIT
---

# Trip claim facts

The fare and the date are on the tickets. No statute.

This is for Travelers starting a travel-insurance claim from tickets they kept. The script is the gate. Fix the draft until `pass` is true. Do not send, post, file, or submit it.

## Ask for

Paste the records first. The draft may use only names, dates, and amounts copied from those records.

Do not invent numbers, names, dates, or quotes. If an input is missing, ask for it.

## Draft

Use this shape. The file `examples/input.json` is a passing example.

```json
{
  "records": "Trip claim. Train fare 126. Departure 2026-05-02.",
  "anchor": "trip claim",
  "fact": "train fare",
  "draft": "This trip claim is for a train fare of 126 on 2026-05-02."
}
```

## Check

From this skill directory:

```bash
python scripts/check.py check input.json
```

Read `pass` and `violations`. If `pass` is false, change the draft and run the script again. Do not delete a violation to make it pass.

## Show this, then stop

Show the draft and the record each number came from. Do not send it.

Ask: Ship it, or change it?
