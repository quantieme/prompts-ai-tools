from typing import List, Optional
from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BinaryTree:
    def __init__(self, root: TreeNode = None):
        """Initialize binary tree with root node."""
        self.root = root

    def inorder_traversal(self) -> List[int]:
        """Return inorder traversal (left, root, right)."""
        result = []

        def inorder(node):
            if node:
                inorder(node.left)
                result.append(node.val)
                inorder(node.right)

        inorder(self.root)
        return result

    def level_order_traversal(self) -> List[List[int]]:
        """Return level-order traversal using BFS."""
        if not self.root:
            return []

        result = []
        queue = deque([self.root])

        while queue:
            level_size = len(queue)
            level = []

            for _ in range(level_size):
                node = queue.popleft()
                level.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(level)

        return result

    def max_depth(self) -> int:
        """Return maximum depth (height) of tree."""
        def depth(node):
            if not node:
                return 0
            return 1 + max(depth(node.left), depth(node.right))

        return depth(self.root)

    def is_balanced(self) -> bool:
        """Check if tree is height-balanced."""
        def check_balance(node):
            if not node:
                return 0, True

            left_height, left_balanced = check_balance(node.left)
            right_height, right_balanced = check_balance(node.right)

            balanced = (
                left_balanced and
                right_balanced and
                abs(left_height - right_height) <= 1
            )

            height = 1 + max(left_height, right_height)
            return height, balanced

        _, is_balanced = check_balance(self.root)
        return is_balanced

    def lowest_common_ancestor(self, p: int, q: int) -> Optional[int]:
        """Find lowest common ancestor of nodes with values p and q."""
        def lca(node):
            if not node or node.val == p or node.val == q:
                return node

            left = lca(node.left)
            right = lca(node.right)

            if left and right:
                return node
            return left if left else right

        result = lca(self.root)
        return result.val if result else None

    def is_valid_bst(self) -> bool:
        """Check if tree is a valid binary search tree."""
        def is_valid(node, min_val, max_val):
            if not node:
                return True

            if not (min_val < node.val < max_val):
                return False

            return (is_valid(node.left, min_val, node.val) and
                    is_valid(node.right, node.val, max_val))

        return is_valid(self.root, float('-inf'), float('inf'))

    def serialize(self) -> str:
        """Serialize tree to string representation."""
        if not self.root:
            return "[]"

        result = []
        queue = deque([self.root])

        while queue:
            node = queue.popleft()

            if node:
                result.append(str(node.val))
                queue.append(node.left)
                queue.append(node.right)
            else:
                result.append("null")

        # Remove trailing nulls
        while result and result[-1] == "null":
            result.pop()

        return "[" + ",".join(result) + "]"

    @staticmethod
    def deserialize(data: str) -> 'BinaryTree':
        """Deserialize string back to tree."""
        if not data or data == "[]":
            return BinaryTree(None)

        # Parse string
        values = data[1:-1].split(",")
        if not values or values[0] == "":
            return BinaryTree(None)

        root = TreeNode(int(values[0]))
        queue = deque([root])
        i = 1

        while queue and i < len(values):
            node = queue.popleft()

            # Process left child
            if i < len(values) and values[i] != "null":
                node.left = TreeNode(int(values[i]))
                queue.append(node.left)
            i += 1

            # Process right child
            if i < len(values) and values[i] != "null":
                node.right = TreeNode(int(values[i]))
                queue.append(node.right)
            i += 1

        return BinaryTree(root)
