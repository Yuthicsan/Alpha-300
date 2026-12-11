**# Day 11: DLL Two-Pointer**

**## Folder Contents & Summary**

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | `palindrome_doubly_linked_list.py` | Use pointers at the head and tail, compare their values, and move inward using `next` and `prev` until the pointers meet or cross. | O(n) | O(1) |
| Primary 2 | `find_pairs_with_given_sum_sorted_dll.py` | Use head and tail pointers to find pairs whose sum equals the target, moving the left pointer forward or right pointer backward based on the current sum. | O(n) | O(1) auxiliary |
| Primary 3 | `find_triplet_with_given_sum_sorted_dll.py` | Fix one node and use two pointers on the remaining sorted DLL to find pairs that complete the target sum. | O(n²) | O(1) auxiliary |