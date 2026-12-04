# Day 4: Cycle Detection (Floyd's Tortoise + Hare)

## Folder Contents & Summary

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | [linked_list_cycle.py](linked_list_cycle.py) | Uses slow and fast pointers. Slow moves one step while fast moves two steps. If they meet, a cycle exists; otherwise, the list ends. | O(N) | O(1) |
| Primary 2 | [linked_list_cycle_ii.py](linked_list_cycle_ii.py) | Uses slow and fast pointers to detect a meeting point inside the cycle. Then moves one pointer from the head and the other from the meeting point one step at a time until they meet at the cycle's starting node. | O(N) | O(1) |
| Primary 3 | [happy_number.py](happy_number.py) | Calculates the sum of squared digits repeatedly and stores visited numbers in a set. Returns true if the sequence reaches 1; otherwise, detects a repeated number and returns false. | O(log N) | O(log N) |