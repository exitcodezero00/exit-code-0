import json

from pydantic import ValidationError

from step3_nested import Signup

clean, rejected, not_strict = [], [], 0
with open("signups.jsonl") as f:
    for line in f:
        try:
            clean.append(Signup.model_validate_json(line))
        except ValidationError:
            rejected.append(json.loads(line))
            continue
        try:
            Signup.model_validate_json(line, strict=True)  # "2" is not a number
        except ValidationError:
            not_strict += 1

with open("clean.json", "w") as f:
    json.dump([s.model_dump(mode="json") for s in clean], f, indent=2)
print(f"clean.json: {len(clean):,} rows ({not_strict} would fail in strict mode)")

partner = sum(row["source"] == "partner" for row in rejected)
print(f"partner form: {partner} of {len(rejected)} rejected rows"
      f" ({partner / len(rejected):.0%})\n")

with open("swapped_ids.json") as f:
    swapped = set(json.load(f))  # the generator's answer key
missed = [s for s in clean if s.id in swapped]
print(f"dates with day and month swapped: {len(swapped)}")
print(f"  rejected by our date rule:      {len(swapped) - len(missed)}")
print(f"  valid, and still in clean.json: {len(missed)}")
s = missed[0]
real = s.signed_up.replace(month=s.signed_up.day, day=s.signed_up.month)
print(f"\nrow {s.id} says {s.signed_up}, the person signed up on {real}")
