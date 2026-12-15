class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


def insert(node, key):
    if node is None:
        return Node(key)
    if key < node.data:
        node.left = insert(node.left, key)
    elif key > node.data:
        node.right = insert(node.right, key)
    return node


def search(node, key):
    if node is None:
        return False
    if key == node.data:
        return True
    if key < node.data:
        return search(node.left, key)
    return search(node.right, key)


def inorder(node):
    if node is None:
        return []
    return inorder(node.left) + [node.data] + inorder(node.right)


def preorder(node):
    if node is None:
        return []
    return [node.data] + preorder(node.left) + preorder(node.right)


def postorder(node):
    if node is None:
        return []
    return postorder(node.left) + postorder(node.right) + [node.data]


if __name__ == "__main__":
    root = None
    for key in [10, 5, 15, 3, 7]:
        root = insert(root, key)
    print(inorder(root), preorder(root), postorder(root))
    print(search(root, 7), search(root, 99))
    root = insert(root, 6)
    root = insert(root, 6)  # duplicate ignored
    print(inorder(root))
