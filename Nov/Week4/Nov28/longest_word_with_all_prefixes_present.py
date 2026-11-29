arr = sorted(input().split())
n = len(arr)
best = ""
for w in arr:
    if len(w) <= len(best):
        continue
    all_prefixes_exist = True
    for end_idx in range(1, len(w)):
        target = w[:end_idx]
        low = 0
        high = n - 1
        found = False
        while low <= high:
            mid = (low + high) // 2
            cand = arr[mid]
            min_l = len(cand) if len(cand) < len(target) else len(target)
            cmp = 0
            for k in range(min_l):
                if ord(cand[k]) < ord(target[k]):
                    cmp = -1
                    break
                elif ord(cand[k]) > ord(target[k]):
                    cmp = 1
                    break
            if cmp == 0:
                if len(cand) < len(target):
                    cmp = -1
                elif len(cand) > len(target):
                    cmp = 1
            if cmp == 0:
                found = True
                break
            elif cmp < 0:
                low = mid + 1
            else:
                high = mid - 1
        if not found:
            all_prefixes_exist = False
            break
    if all_prefixes_exist:
        best = w
print(best)