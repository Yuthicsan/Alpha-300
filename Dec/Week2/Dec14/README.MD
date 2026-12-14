**# Day 14: Sort a DLL (Insertion Sort + Merge Sort)**

**## Folder Contents & Summary**

| Type | File | Approach | Time | Space |
|---|---|---|---|---|
| Primary 1 | `sort_dll_insertion_sort.py` | Traverse the DLL node by node and insert each node into its correct sorted position by rewiring the `prev` and `next` pointers. | O(n²) | O(1) |
| Primary 2 | `sort_dll_merge_sort.py` | Recursively divide the DLL into halves, sort each half, and merge the sorted halves while maintaining both `prev` and `next` pointers. | O(n log n) | O(log n) |
| Primary 3 | `flatten_multilevel_doubly_linked_list.py` | Use a stack to store next nodes, connect child lists in depth-first order, and update the `prev` and `next` pointers while removing child links. | O(n) | O(n) |