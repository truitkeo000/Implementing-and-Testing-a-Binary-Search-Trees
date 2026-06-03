"""
Name: Keona Truitt
Assignment: Binary Search Tree Tests
Date: June 2026

Description:
This program contains unit tests for the Binary Search Tree
implementation. The tests verify insertion, search, deletion,
in-order traversal, and several edge cases including duplicate
values and deleting values that do not exist in the tree.
"""

import unittest
from bst import BinarySearchTree


class TestBinarySearchTree(unittest.TestCase):

    # Insert tests
    def test_duplicate_insert(self):

        bst = BinarySearchTree()

        bst.insert(10)
        bst.insert(10)

        self.assertEqual(
            bst.inorder_traversal(),
            [10]
        )

    def test_insert_empty_tree(self):

        bst = BinarySearchTree()

        bst.insert(10)

        self.assertEqual(
            bst.inorder_traversal(),
            [10]
        )

    def test_insert_multiple_values(self):

        bst = BinarySearchTree()

        for value in [50, 30, 70, 20, 40]:
            bst.insert(value)

        self.assertEqual(
            bst.inorder_traversal(),
            [20, 30, 40, 50, 70]
        )

    # Search tests

    def test_search_existing_value(self):

        bst = BinarySearchTree()

        for value in [50, 30, 70]:
            bst.insert(value)

        self.assertTrue(
            bst.search(30)
        )

    def test_search_missing_value(self):

        bst = BinarySearchTree()

        for value in [50, 30, 70]:
            bst.insert(value)

        self.assertFalse(
            bst.search(100)
        )

    # Delete tests

    def test_delete_leaf_node(self):

        bst = BinarySearchTree()

        for value in [50, 30, 70, 20]:
            bst.insert(value)

        bst.delete(20)

        self.assertEqual(
            bst.inorder_traversal(),
            [30, 50, 70]
        )

    def test_delete_one_child(self):

        bst = BinarySearchTree()

        for value in [50, 30, 70, 20]:
            bst.insert(value)

        bst.delete(30)

        self.assertEqual(
            bst.inorder_traversal(),
            [20, 50, 70]
        )

    def test_delete_two_children(self):

        bst = BinarySearchTree()

        for value in [50, 30, 70, 20, 40, 60, 80]:
            bst.insert(value)

        bst.delete(50)

        self.assertEqual(
            bst.inorder_traversal(),
            [20, 30, 40, 60, 70, 80]
        )

    # Edge case

    def test_delete_nonexistent_value(self):

        bst = BinarySearchTree()

        for value in [50, 30, 70]:
            bst.insert(value)

        bst.delete(100)

        self.assertEqual(
            bst.inorder_traversal(),
            [30, 50, 70]
        )


if __name__ == "__main__":
    unittest.main()

