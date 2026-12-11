# 2026-12-07 | 25-minute recall.py | first attempt without notes or AI
# 0–18 min: Nov 11 GitHub recall — nested loops and object references
# Pair every aircraft with every check, grouped by check, using ordinary loops. Verify order and total count.
aircraft = ["KC-135", "C-17"]
checks = ["walkaround", "hydraulics", "avionics"]

def pair_by_check(aircraft, checks):
    pair = [(ac, chks) for ac in aircraft for chks in checks]
    return pair
x = pair_by_check(aircraft, checks)

# Write two checks here and run them. Save this first attempt before repairs.
print("list:", x)
print("count", len(x))
# 18–25 min: record = ("KC-135", [2.5])
# Predict whether appending to record[1] works and whether replacing record[1] works.
# so appending means changing and same with replacing so no it would not work because it is a tuple
# Try each separately. Explain what the tuple holds.
# Log one mistake or uncertainty below.
record = ("KC-135", [2.5])
# record.append('2')
record[1] = [2.6]
print(record)