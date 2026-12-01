# Day 1: Build a Singly Linked List

## Folder Contents & Summary

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | [design_singly_linked_list.py](design_singly_linked_list.py) | Uses a dummy head node and size variable. Supports get, insertion at head/tail/index, and deletion by updating pointers. | O(N) | O(N) |
| Primary 2 | [count_nodes_in_a_linked_list.py](count_nodes_in_a_linked_list.py) | Traverses the linked list from head to `None`, incrementing a counter for each node. | O(N) | O(1) |
| Primary 3 | [insert_at_head_of_linked_list.py](insert_at_head_of_linked_list.py) | Creates a new node, links it to the current head, and returns it as the new head. | O(1) | O(1) |