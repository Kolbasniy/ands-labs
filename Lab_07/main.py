from typing import Optional
from dataclasses import dataclass


@dataclass
class TreeNode:
    key: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None
    height: int = 1


class AVLTree:
    def insert(self, root: Optional[TreeNode], key: int) -> TreeNode:
        if root is None:
            return TreeNode(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        return self._rebalance(root)

    def delete(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        if root is None:
            return None

        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left

            successor = self.get_min_value_TreeNode(root.right)
            root.key = successor.key
            root.right = self.delete(root.right, successor.key)

        return self._rebalance(root)

    def _rebalance(self, root: TreeNode) -> TreeNode:
        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))
        balance = self.get_balance(root)

        if balance > 1:
            assert root.left is not None
            if self.get_balance(root.left) < 0:
                root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        if balance < -1:
            assert root.right is not None
            if self.get_balance(root.right) > 0:
                root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def left_rotate(self, root: TreeNode) -> TreeNode:
        assert root.right is not None
        new_root = root.right
        middle_subtree = new_root.left

        new_root.left = root
        root.right = middle_subtree

        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))
        new_root.height = 1 + max(
            self.get_height(new_root.left),
            self.get_height(new_root.right),
        )

        return new_root

    def right_rotate(self, root: TreeNode) -> TreeNode:
        assert root.left is not None
        new_root = root.left
        middle_subtree = new_root.right

        new_root.right = root
        root.left = middle_subtree

        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))
        new_root.height = 1 + max(
            self.get_height(new_root.left),
            self.get_height(new_root.right),
        )

        return new_root

    def get_height(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        return root.height

    def get_balance(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0
        return self.get_height(root.left) - self.get_height(root.right)

    def get_min_value_TreeNode(self, root: TreeNode) -> TreeNode:
        while root.left is not None:
            root = root.left
        return root

    def print_tree(
        self,
        root: Optional[TreeNode],
        level: int = 0,
        prefix: str = "Root: ",
    ) -> None:
        if root is None:
            return

        print(" " * (level * 4) + prefix + str(root.key))
        if root.left is not None:
            self.print_tree(root.left, level + 1, "L--- ")
        if root.right is not None:
            self.print_tree(root.right, level + 1, "R--- ")


if __name__ == "__main__":
    tree = AVLTree()
    root = None

    print("--- Вставка элементов ---")
    elements_to_insert = [10, 20, 30, 40, 50, 25]
    for element in elements_to_insert:
        root = tree.insert(root, element)
        print(f"\nДерево после добавления {element}:")
        tree.print_tree(root)

    print("\n--- Удаление элемента ---")
    root = tree.delete(root, 30)
    print("\nДерево после удаления 30:")
    tree.print_tree(root)
