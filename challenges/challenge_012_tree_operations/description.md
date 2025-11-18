# Challenge 12: Binary Tree Operations

**Difficulty**: Medium
**Category**: Algorithms
**Estimated Time**: 25 minutes

## Problem

Implement common binary tree operations including traversals, queries, and modifications.

## Requirements

First, define a tree node:
```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
```

Then implement a `BinaryTree` class:
```python
class BinaryTree:
    def __init__(self, root: TreeNode = None):
        """Initialize binary tree with root node."""
        pass

    def inorder_traversal(self) -> List[int]:
        """Return inorder traversal (left, root, right)."""
        pass

    def level_order_traversal(self) -> List[List[int]]:
        """
        Return level-order traversal.

        Returns:
            List where each element is a list of values at that level
        """
        pass

    def max_depth(self) -> int:
        """Return maximum depth (height) of tree."""
        pass

    def is_balanced(self) -> bool:
        """
        Check if tree is height-balanced.

        A tree is balanced if height difference of subtrees ≤ 1 for all nodes.
        """
        pass

    def lowest_common_ancestor(self, p: int, q: int) -> int:
        """
        Find lowest common ancestor of nodes with values p and q.

        Returns:
            Value of LCA node, or None if not found
        """
        pass

    def is_valid_bst(self) -> bool:
        """
        Check if tree is a valid binary search tree.

        A BST satisfies: left < root < right for all nodes.
        """
        pass

    def serialize(self) -> str:
        """Serialize tree to string representation."""
        pass

    @staticmethod
    def deserialize(data: str) -> 'BinaryTree':
        """Deserialize string back to tree."""
        pass
```

## Example

```python
#       3
#      / \
#     9   20
#        /  \
#       15   7

root = TreeNode(3)
root.left = TreeNode(9)
root.right = TreeNode(20)
root.right.left = TreeNode(15)
root.right.right = TreeNode(7)

tree = BinaryTree(root)

tree.inorder_traversal()  # [9, 3, 15, 20, 7]
tree.level_order_traversal()  # [[3], [9, 20], [15, 7]]
tree.max_depth()  # 3
tree.is_balanced()  # True
```

## Constraints

- 0 ≤ number of nodes ≤ 1,000
- -1000 ≤ node values ≤ 1000
- Node values may not be unique

## Evaluation Criteria

1. **Correctness**: All methods work correctly
2. **Efficiency**: Use appropriate algorithms (recursion, iteration, BFS/DFS)
3. **Edge Cases**: Handle empty tree, single node, unbalanced trees
4. **Code Quality**: Clean recursive/iterative implementations
