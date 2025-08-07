class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def sumOfLeftLeaves(root):
    if not root:
        return 0
    if root.left and not root.left.left and not root.left.right:
        return root.left.val + sumOfLeftLeaves(root.right)
    return sumOfLeftLeaves(root.left) + sumOfLeftLeaves(root.right)

node = TreeNode(3)
node.left = TreeNode(9)
node.right = TreeNode(20, TreeNode(15), TreeNode(7))
print(sumOfLeftLeaves(node)) 
