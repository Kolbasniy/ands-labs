from dataclasses import dataclass
from typing import List, Optional


@dataclass
class TreeNode:
    value: int
    left: Optional["TreeNode"] = None
    right: Optional["TreeNode"] = None
    red: bool = True

@dataclass
class RedBlackTree:
    root: Optional[TreeNode] = None

    def is_red(self, node: Optional[TreeNode]) -> bool:
        return node is not None and node.red

    def rotate_left(self, node: TreeNode) -> TreeNode:
        assert node.right is not None
        new_root = node.right
        node.right = new_root.left
        new_root.left = node

        new_root.red = node.red
        node.red = True
        return new_root

    def rotate_right(self, node: TreeNode) -> TreeNode:
        assert node.left is not None
        new_root = node.left
        node.left = new_root.right
        new_root.right = node

        new_root.red = node.red
        node.red = True
        return new_root

    def flip_colors(self, node: TreeNode) -> None:
        assert node.left is not None
        assert node.right is not None

        node.red = not node.red
        node.left.red = not node.left.red
        node.right.red = not node.right.red

    def insert(self, value: int) -> None:
        self.root = self._insert(self.root, value)
        if self.root is not None:
            self.root.red = False

    def _insert(self, node: Optional[TreeNode], value: int) -> TreeNode:
        if node is None:
            return TreeNode(value)

        if value < node.value:
            node.left = self._insert(node.left, value)
        elif value > node.value:
            node.right = self._insert(node.right, value)
        else:
            return node

        if self.is_red(node.right) and not self.is_red(node.left):
            node = self.rotate_left(node)

        if node.left is not None and self.is_red(node.left):
            if self.is_red(node.left.left):
                node = self.rotate_right(node)

        if self.is_red(node.left) and self.is_red(node.right):
            self.flip_colors(node)

        return node

    def get_values(self, node: Optional[TreeNode]) -> List[int]:
        if node is None:
            return []

        return (
            self.get_values(node.left)
            + [node.value]
            + self.get_values(node.right)
        )

    def _contains(self, value: int) -> bool:
        node = self.root
        while node is not None:
            if value < node.value:
                node = node.left
            elif value > node.value:
                node = node.right
            else:
                return True
        return False

    def delete(self, value: int) -> None:
        if not self._contains(value):
            return

        assert self.root is not None
        if not self.is_red(self.root.left) and not self.is_red(self.root.right):
            self.root.red = True

        self.root = self._delete(self.root, value)
        if self.root is not None:
            self.root.red = False

    def _delete(self, node: TreeNode, value: int) -> Optional[TreeNode]:
        if value < node.value:
            assert node.left is not None
            if not self.is_red(node.left) and not self.is_red(node.left.left):
                node = self._move_red_left(node)
            assert node.left is not None
            node.left = self._delete(node.left, value)
        else:
            if self.is_red(node.left):
                node = self.rotate_right(node)

            if value == node.value and node.right is None:
                return None

            assert node.right is not None
            if not self.is_red(node.right) and not self.is_red(node.right.left):
                node = self._move_red_right(node)

            assert node.right is not None
            if value == node.value:
                successor = self._minimum(node.right)
                node.value = successor.value
                node.right = self._delete_min(node.right)
            else:
                assert node.right is not None
                node.right = self._delete(node.right, value)

        return self._fix_up(node)

    def _delete_min(self, node: TreeNode) -> Optional[TreeNode]:
        if node.left is None:
            return None

        if not self.is_red(node.left) and not self.is_red(node.left.left):
            node = self._move_red_left(node)

        assert node.left is not None
        node.left = self._delete_min(node.left)
        return self._fix_up(node)

    def _minimum(self, node: TreeNode) -> TreeNode:
        while node.left is not None:
            node = node.left
        return node

    def _move_red_left(self, node: TreeNode) -> TreeNode:
        self.flip_colors(node)
        if node.right is not None and self.is_red(node.right.left):
            node.right = self.rotate_right(node.right)
            node = self.rotate_left(node)
            self.flip_colors(node)
        return node

    def _move_red_right(self, node: TreeNode) -> TreeNode:
        self.flip_colors(node)
        if node.left is not None and self.is_red(node.left.left):
            node = self.rotate_right(node)
            self.flip_colors(node)
        return node

    def _fix_up(self, node: TreeNode) -> TreeNode:
        if self.is_red(node.right):
            node = self.rotate_left(node)

        if node.left is not None and self.is_red(node.left):
            if self.is_red(node.left.left):
                node = self.rotate_right(node)

        if self.is_red(node.left) and self.is_red(node.right):
            self.flip_colors(node)

        return node

    def print_tree(
        self,
        node: Optional[TreeNode],
        level: int = 0,
        prefix: str = "Root: ",
    ) -> None:
        if node is None:
            return

        color = "R" if node.red else "B"
        print(" " * (level * 4) + prefix + f"{node.value} ({color})")

        if node.left is not None:
            self.print_tree(node.left, level + 1, "L--- ")
        if node.right is not None:
            self.print_tree(node.right, level + 1, "R--- ")


if __name__ == "__main__":
    tree = RedBlackTree()
    elements_to_insert = [10, 20, 30, 15, 25, 5, 1]

    print("--- Вставка элементов ---")
    for element in elements_to_insert:
        tree.insert(element)
        print(f"\nДерево после добавления {element}:")
        tree.print_tree(tree.root)

    print("\n--- Удаление элемента ---")
    value_to_delete = 20
    tree.delete(value_to_delete)
    print(f"\nДерево после удаления {value_to_delete}:")
    tree.print_tree(tree.root)
