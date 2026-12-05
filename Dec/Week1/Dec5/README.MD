# Day 5: Merge Sorted Lists

## Folder Contents & Summary

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | [merge_two_sorted_lists.py](merge_two_sorted_lists.py) | Uses a dummy node and tail pointer to compare the current nodes of both sorted lists. Attaches the smaller node to the merged list, advances its pointer, and finally attaches the remaining nodes. | O(N + M) | O(1) |
| Primary 2 | [add_two_numbers_linked_list.py](add_two_numbers_linked_list.py) | Traverses both lists together, adds corresponding digits and carry, creates a new node using the remainder, and calculates the next carry using integer division. Continues until both lists and carry are exhausted. | O(max(N, M)) | O(max(N, M)) |
| Primary 3 | [add_1_to_a_linked_list_number.py](add_1_to_a_linked_list_number.py) | Reverses the linked list, adds one while propagating carry through the digits, creates a new node if a final carry remains, and reverses the list again to restore the original order. | O(N) | O(1) auxiliary |