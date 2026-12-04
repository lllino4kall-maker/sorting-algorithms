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


def get_single_child_nodes(root_node):
    result = []

    def inorder(node):
        if not node:
            return
        inorder(node.left)
        if (node.left is None) != (node.right is None):
            result.append(node.val)
        inorder(node.right)

    inorder(root_node)
    return result


if __name__ == "__main__":
    # Читаем одну строку (Enter завершит ввод)
    line = input("Введите числа: ")
    seq = list(map(int, line.split()))

    root_node = build_tree(seq)
    ans = get_single_child_nodes(root_node)

    for x in ans:
        print(x)