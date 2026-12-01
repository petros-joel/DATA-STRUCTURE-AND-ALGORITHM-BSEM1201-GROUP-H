from collections import deque


# Create a node for the binary tree
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


# Pre-order: Root, Left, Right
def preorder(root):
    if root is not None:
        print(root.value, end=" ")
        preorder(root.left)
        preorder(root.right)


# In-order: Left, Root, Right
def inorder(root):
    if root is not None:
        inorder(root.left)
        print(root.value, end=" ")
        inorder(root.right)


# Post-order: Left, Right, Root
def postorder(root):
    if root is not None:
        postorder(root.left)
        postorder(root.right)
        print(root.value, end=" ")


# Level-order: Visit nodes level by level
def levelorder(root):
    if root is None:
        return

    queue = deque([root])

    while queue:
        current = queue.popleft()
        print(current.value, end=" ")

        if current.left:
            queue.append(current.left)

        if current.right:
            queue.append(current.right)


# Build the exact tree supplied in the project guide
nodes = [None] + [Node(i) for i in range(1, 32)]

for i in range(1, 16):
    nodes[i].left = nodes[2 * i]
    nodes[i].right = nodes[2 * i + 1]


# Display all four traversals
root = nodes[1]

print("BINARY TREE TRAVERSALS")
print("----------------------")

print("\nPre-order Traversal:")
preorder(root)

print("\n\nIn-order Traversal:")
inorder(root)

print("\n\nPost-order Traversal:")
postorder(root)

print("\n\nLevel-order Traversal:")
levelorder(root)

print("\n")