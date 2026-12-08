**# Day 8: Build a Doubly Linked List (Prev + Next)**

**## Folder Contents & Summary**

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | `design_doubly_linked_list.py` | Implement a doubly linked list with nodes containing `prev` and `next` pointers, supporting insertion, deletion, and retrieval operations. | O(n) for indexed operations; O(1) for head/tail operations | O(n) |
| Primary 2 | `insert_at_head_dll.py` | Create a new node, connect it before the current head, update the old head's `prev` pointer, and maintain the tail when the list is empty. | O(1) | O(1) |
| Primary 3 | `insert_at_tail_dll.py` | Create a new node, connect it after the current tail, update the old tail's `next` pointer, and maintain the head when the list is empty. | O(1) | O(1) |