"""
Name: Keona Truitt
Assignment: Binary Search Tree
Date: June 2026

Description:
This program implements a Binary Search Tree (BST) in Python.
The BST supports insertion, search, deletion, and in-order
traversal operations. The program also includes a demonstration
of BST functionality by inserting values, searching for values,
and deleting nodes from the tree.
"""


class TreeNode:

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:

    def __init__(self):
        self.root = None

    def insert(self, value):
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):

        if node is None:
            return TreeNode(value)

        if value < node.value:
            node.left = self._insert(node.left, value)

        elif value > node.value:
            node.right = self._insert(node.right, value)

        return node

    def search(self, value):
        return self._search(self.root, value)

    def _search(self, node, value):

        if node is None:
            return False

        if value == node.value:
            return True

        if value < node.value:
            return self._search(node.left, value)

        return self._search(node.right, value)

    def delete(self, value):
        self.root = self._delete(self.root, value)

    def _delete(self, node, value):

        if node is None:
            return None

        if value < node.value:
            node.left = self._delete(node.left, value)

        elif value > node.value:
            node.right = self._delete(node.right, value)

        else:

            if node.left is None:
                return node.right

            if node.right is None:
                return node.left

            successor = self._find_min(node.right)

            node.value = successor.value

            node.right = self._delete(node.right, successor.value)

        return node

    def _find_min(self, node):

        while node.left is not None:
            node = node.left

        return node

    def inorder_traversal(self):

        values = []

        self._inorder(self.root, values)

        return values

    def _inorder(self, node, values):

        if node is not None:

            self._inorder(node.left, values)

            values.append(node.value)

            self._inorder(node.right, values)


if __name__ == "__main__":

    bst = BinarySearchTree()

    values = [50, 30, 70, 20, 40, 60, 80]

    for value in values:
        bst.insert(value)

    print("In-order traversal:", bst.inorder_traversal())

    print("Search 40:", bst.search(40))

    print("Search 100:", bst.search(100))

    bst.delete(20)
    print("After deleting 20:", bst.inorder_traversal())

    bst.delete(30)
    print("After deleting 30:", bst.inorder_traversal())

    bst.delete(50)
    print("After deleting 50:", bst.inorder_traversal())
