from bst import insert, search, inorder, preorder, postorder

categories = [
    "Java", "Cloud", "Python", "AI",
    "DevOps", "Machine Learning", "Web Development"
]
root = None
for category in categories:
    root = insert(root, category)

print("Inorder:", " | ".join(inorder(root)))
print("Preorder:", " | ".join(preorder(root)))
print("Postorder:", " | ".join(postorder(root)))
print("DevOps found:", search(root, "DevOps"))
print("SQL found:", search(root, "SQL"))

root = insert(root, "SQL")
print("After insert:", " | ".join(inorder(root)))
print("SQL found:", search(root, "SQL"))
