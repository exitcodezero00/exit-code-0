import json
from collections import Counter

from pydantic import ValidationError

from step3_nested import Signup

rows, rejected, problems = Counter(), Counter(), Counter()
with open("signups.jsonl") as f:
    for line in f:
        source = json.loads(line)["source"]
        rows[source] += 1
        try:
            Signup.model_validate_json(line)
        except ValidationError as error:
            rejected[source] += 1
            for e in error.errors():
                field = ".".join(map(str, e["loc"])) or "(whole row)"
                problems[field, e["type"]] += 1

bad = rejected.total()
print(f"{rows.total():,} rows: {rows.total() - bad:,} valid, {bad} rejected\n")
for (field, kind), count in problems.most_common():
    print(f"{count:4}  {field:24} {kind}")

print(f"\n{'source':8} {'rows':>5} {'rejected':>9} {'share of rejected':>18}")
for source, count in rejected.most_common():
    print(f"{source:8} {rows[source]:5} {count:9} {count / bad:18.0%}")
