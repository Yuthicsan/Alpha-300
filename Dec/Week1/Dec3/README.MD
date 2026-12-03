# Day 3: Fast + Slow Pointer

## Folder Contents & Summary

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | [middle_of_the_linked_list.py](middle_of_the_linked_list.py) | Uses slow and fast pointers. Slow moves one step while fast moves two steps; slow reaches the middle when fast reaches the end. | O(N) | O(1) |
| Primary 2 | [nth_node_from_end_of_linked_list.py](nth_node_from_end_of_linked_list.py) | Moves the fast pointer K steps ahead, then advances both pointers until fast reaches the end. | O(N) | O(1) |
| Primary 3 | [remove_nth_node_from_end_of_list.py](remove_nth_node_from_end_of_list.py) | Uses fast and slow pointers with an N-step gap, then bypasses the target node. | O(N) | O(1) |