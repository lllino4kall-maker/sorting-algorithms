class TreeNode:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None


def insert(root_node, val):
    if root_node is None:
        return TreeNode(val)
    if val < root_node.val:
        root_node.left = insert(root_node.left, val)
    elif val > root_node.val:
        root_node.right = insert(root_node.right, val)
    return root_node


def build_tree(sequence):
    root_node = None
    for val in sequence:
        if val == 0:
            break
        root_node = insert(root_node, val)
    return root_node


def is_balanced(root_node):
    def check_height(node):
        if not node:
            return 0

        left_height = check_height(node.left)
        if left_height == -1:
            return -1  # Левое поддерево несбалансировано

        right_height = check_height(node.right)
        if right_height == -1:
            return -1  # Правое поддерево несбалансировано

        # Если разница высот больше 1, дерево несбалансировано
        if abs(left_height - right_height) > 1:
            return -1

        # Возвращаем высоту текущего узла
        return max(left_height, right_height) + 1

    return check_height(root_node) != -1


if __name__ == "__main__":
    # Читаем одну строку (Enter завершит ввод)
    line = input("Введите числа: ")
    seq = list(map(int, line.split()))

    root_node = build_tree(seq)

    if is_balanced(root_node):
        print("YES")
    else:
        print("NO")
