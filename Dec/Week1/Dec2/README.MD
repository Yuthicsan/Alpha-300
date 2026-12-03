# Day 2: Traversal + Reversal

## Folder Contents & Summary

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | [reverse_linked_list.py](reverse_linked_list.py) | Uses three pointers (`prev`, `curr`, `next_node`) to reverse links iteratively, one node at a time. | O(N) | O(1) |
| Primary 2 | [reverse_linked_list_from_m_to_n.py](reverse_linked_list_from_m_to_n.py) | Uses a dummy node and repeatedly moves the next node to the front of the sublist being reversed. | O(N) | O(1) |
| Primary 3 | [print_linked_list_in_reverse.py](print_linked_list_in_reverse.py) | Uses recursion to reach the last node, then prints each node while the recursive calls return. | O(N) | O(N) |