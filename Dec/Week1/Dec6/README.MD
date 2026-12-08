**# Day 6: Delete / Remove Nodes**

**## Folder Contents & Summary**

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | `remove_duplicates_sorted_list.py` | Traverse the sorted linked list and skip consecutive duplicate nodes by updating the `next` pointer. | O(n) | O(1) |
| Primary 2 | `remove_duplicates_sorted_list_ii.py` | Use a dummy node and pointer checks to remove every value that appears more than once, keeping only distinct values. | O(n) | O(1) |
| Primary 3 | `remove_linked_list_elements.py` | Use a dummy node to simplify removing all nodes whose values match the target value. | O(n) | O(1) |