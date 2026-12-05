<h2><a href="https://leetcode.com/problems/linked-list-cycle/">141. Linked List Cycle</a></h2> <img src='https://img.shields.io/badge/Difficulty-Easy-brightgreen' alt='Difficulty: Easy' /><hr>

<p>Given <code>head</code>, the head of a linked list, determine if the linked list has a cycle in it.</p>

### Approach & Complexity
- **Floyd's Tortoise & Hare** (`slow` +1, `fast` +2) checking `fast is not None and fast.next is not None`.
- **Time Complexity:** `O(N)`
- **Space Complexity:** `O(1)`
