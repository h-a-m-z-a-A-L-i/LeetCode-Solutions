# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:
        inorder_idx = {val: idx for idx, val in enumerate(inorder)}
        postorder_idx = len(postorder) - 1

        def build(left: int, right: int) -> TreeNode | None:
            nonlocal postorder_idx
            if left > right:
                return None

            root_val = postorder[postorder_idx]
            postorder_idx -= 1

            mid = inorder_idx[root_val]
            root = TreeNode(root_val)

            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)
            return root

        return build(0, len(inorder) - 1)