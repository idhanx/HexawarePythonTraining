from node import Node


def count_nodes(node):
    if node is None:
        return 0
    left_count = count_nodes(node.left)
    right_count = count_nodes(node.right)
    return 1 + left_count + right_count


if __name__ == "__main__":
    root = Node(50)
    root.left = Node(30)
    root.right = Node(70)
    root.left.left = Node(20)
    root.left.right = Node(40)
    print(count_nodes(root))
