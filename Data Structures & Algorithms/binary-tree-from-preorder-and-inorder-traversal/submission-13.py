# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        pos = {v: i for i, v in enumerate(inorder)}   # 取代 inorder.index
        self.pre = 0                                   # 取代 preorder 切片

        def build(l, r):                               # 取代 inorder 切片
            if l > r:
                return None
            val = preorder[self.pre]; self.pre += 1
            root = TreeNode(val)
            m = pos[val]
            root.left = build(l, m - 1)                # 必须先建左子树
            root.right = build(m + 1, r)
            return root
        return build(0, len(inorder) - 1)