def is_safe(levels):
    diffs = [levels[i+1] - levels[i] for i in range(len(levels)-1)]
    all_inc = all(1 <= d <= 3 for d in diffs)
    all_dec = all(-3 <= d <= -1 for d in diffs)
    return all_inc or all_dec

with open("input.txt") as f:
    reports = [[int(x) for x in line.split()] for line in f]

safe = sum(1 for r in reports if is_safe(r))
print(safe)