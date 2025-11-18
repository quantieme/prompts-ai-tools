import pytest
from solution import BinaryTree, TreeNode


class TestBinaryTree:
    """Test suite for binary tree operations."""

    def create_sample_tree(self):
        """
        Create sample tree:
              3
             / \
            9  20
              /  \
             15   7
        """
        root = TreeNode(3)
        root.left = TreeNode(9)
        root.right = TreeNode(20)
        root.right.left = TreeNode(15)
        root.right.right = TreeNode(7)
        return BinaryTree(root)

    def test_inorder_traversal(self):
        """Test inorder traversal."""
        tree = self.create_sample_tree()
        assert tree.inorder_traversal() == [9, 3, 15, 20, 7]

    def test_inorder_empty_tree(self):
        """Test inorder traversal on empty tree."""
        tree = BinaryTree()
        assert tree.inorder_traversal() == []

    def test_level_order_traversal(self):
        """Test level-order traversal."""
        tree = self.create_sample_tree()
        expected = [[3], [9, 20], [15, 7]]
        assert tree.level_order_traversal() == expected

    def test_level_order_empty_tree(self):
        """Test level-order on empty tree."""
        tree = BinaryTree()
        assert tree.level_order_traversal() == []

    def test_max_depth(self):
        """Test maximum depth calculation."""
        tree = self.create_sample_tree()
        assert tree.max_depth() == 3

    def test_max_depth_empty(self):
        """Test depth of empty tree."""
        tree = BinaryTree()
        assert tree.max_depth() == 0

    def test_max_depth_single_node(self):
        """Test depth of single node."""
        tree = BinaryTree(TreeNode(1))
        assert tree.max_depth() == 1

    def test_is_balanced_true(self):
        """Test balanced tree."""
        tree = self.create_sample_tree()
        assert tree.is_balanced() is True

    def test_is_balanced_false(self):
        """Test unbalanced tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.left.left = TreeNode(3)
        tree = BinaryTree(root)
        assert tree.is_balanced() is False

    def test_is_balanced_empty(self):
        """Test empty tree is balanced."""
        tree = BinaryTree()
        assert tree.is_balanced() is True

    def test_lowest_common_ancestor(self):
        """Test finding LCA."""
        root = TreeNode(3)
        root.left = TreeNode(5)
        root.right = TreeNode(1)
        root.left.left = TreeNode(6)
        root.left.right = TreeNode(2)
        tree = BinaryTree(root)

        assert tree.lowest_common_ancestor(5, 1) == 3
        assert tree.lowest_common_ancestor(6, 2) == 5

    def test_lca_node_is_ancestor(self):
        """Test LCA when one node is ancestor of other."""
        root = TreeNode(3)
        root.left = TreeNode(5)
        root.left.left = TreeNode(6)
        tree = BinaryTree(root)

        assert tree.lowest_common_ancestor(5, 6) == 5

    def test_is_valid_bst_true(self):
        """Test valid BST."""
        root = TreeNode(5)
        root.left = TreeNode(3)
        root.right = TreeNode(7)
        root.left.left = TreeNode(1)
        root.left.right = TreeNode(4)
        tree = BinaryTree(root)

        assert tree.is_valid_bst() is True

    def test_is_valid_bst_false(self):
        """Test invalid BST."""
        root = TreeNode(5)
        root.left = TreeNode(3)
        root.right = TreeNode(7)
        root.right.left = TreeNode(4)  # Invalid: 4 < 5
        tree = BinaryTree(root)

        assert tree.is_valid_bst() is False

    def test_is_valid_bst_empty(self):
        """Test empty tree is valid BST."""
        tree = BinaryTree()
        assert tree.is_valid_bst() is True

    def test_serialize_deserialize(self):
        """Test serialization and deserialization."""
        tree = self.create_sample_tree()

        serialized = tree.serialize()
        deserialized = BinaryTree.deserialize(serialized)

        assert tree.inorder_traversal() == deserialized.inorder_traversal()
        assert tree.level_order_traversal() == deserialized.level_order_traversal()

    def test_serialize_empty_tree(self):
        """Test serializing empty tree."""
        tree = BinaryTree()
        assert tree.serialize() == "[]"

        deserialized = BinaryTree.deserialize("[]")
        assert deserialized.root is None

    def test_serialize_single_node(self):
        """Test serializing single node."""
        tree = BinaryTree(TreeNode(1))
        serialized = tree.serialize()

        deserialized = BinaryTree.deserialize(serialized)
        assert deserialized.root.val == 1
        assert deserialized.root.left is None
        assert deserialized.root.right is None

    def test_complex_tree(self):
        """Test all operations on complex tree."""
        root = TreeNode(1)
        root.left = TreeNode(2)
        root.right = TreeNode(3)
        root.left.left = TreeNode(4)
        root.left.right = TreeNode(5)
        root.right.left = TreeNode(6)
        root.right.right = TreeNode(7)
        tree = BinaryTree(root)

        assert tree.max_depth() == 3
        assert tree.is_balanced() is True
        assert tree.inorder_traversal() == [4, 2, 5, 1, 6, 3, 7]
        assert len(tree.level_order_traversal()) == 3
