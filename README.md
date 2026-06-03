# Binary Search Tree Assignment

## Overview

In this project, I implemented a Binary Search Tree (BST) in Python.

The BST supports insertion, search, deletion, and in-order traversal operations.

I also created unit tests using Python's unittest framework to verify that each operation works correctly and handles edge cases.

---

## Problem

The goal of this assignment is to build a Binary Search Tree and test its functionality.

The tree should support:

- Insert
- Search
- Delete
- In-order traversal

The program should also correctly handle edge cases such as deleting values that do not exist and inserting into an empty tree.

## Approach

I created a TreeNode class to represent each node in the tree.

I then created a BinarySearchTree class that contains methods for insertion, search, deletion, and in-order traversal.

The deletion method handles:

- Nodes with no children
- Nodes with one child
- Nodes with two children

The in-order traversal method is used to verify that values are stored in the correct order.

## Test Cases

I used Python's unittest framework to test the BST.

### Normal Cases

- Insert into an empty tree
- Insert multiple values
- Search for an existing value
- Delete a leaf node
- Delete a node with one child
- Delete a node with two children

### Edge Cases

- Search for a value that does not exist
- Delete a value that does not exist

## Time and Space Complexity

### Average Case

- Insert: O(log n)
- Search: O(log n)
- Delete: O(log n)

### Worst Case

- Insert: O(n)
- Search: O(n)
- Delete: O(n)

### Space Complexity

- O(n)

## Files

- bst.py → Binary Search Tree implementation
- test_bst.py → Unit tests
- README.md → Project explanation and analysis

## Notes

This project helped me practice:

- Binary Search Trees
- Recursive algorithms
- Tree traversal
- Unit testing
- Edge case analysis
- Time and space complexity analysis

