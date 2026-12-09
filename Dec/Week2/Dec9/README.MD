**# Day 9: DLL Traversal (Bidirectional) + Reverse**

**## Folder Contents & Summary**

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | `reverse_doubly_linked_list.py` | Swap the `prev` and `next` pointers of every node while traversing the original list, then return the new head. | O(n) | O(1) |
| Primary 2 | `print_dll_forward_backward.py` | Traverse from head to tail using `next`, then traverse from tail to head using `prev` to print the list in both directions. | O(n) | O(1) |
| Primary 3 | `delete_nth_node_from_end_dll.py` | Use fast and slow pointers to locate the nth node from the end, then unlink it by updating both `prev` and `next` pointers. | O(n) | O(1) |