**# Day 13: Advanced DLL Operations**

**## Folder Contents & Summary**

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | `rotate_doubly_linked_list.py` | Connect the tail to the head to form a circular DLL, move `p` nodes to locate the new head, then break the circular connection and update the boundary pointers. | O(n) | O(1) |
| Primary 2 | `clone_doubly_linked_list_random_pointer.py` | Use a HashMap to create copies of all nodes, then connect each copied node's `next`, `prev`, and `random` pointers to the corresponding copied nodes. | O(n) | O(n) |
| Primary 3 | `reverse_dll_in_groups_of_k.py` | Reverse each group of up to `k` nodes by swapping `prev` and `next` pointers, then reconnect consecutive groups while maintaining both links. | O(n) | O(1) |