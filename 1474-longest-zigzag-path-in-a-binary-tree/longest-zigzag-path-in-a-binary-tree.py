
class Solution(object):
    def longestZigZag(self, root):
        ans = [0]

        def dfs(node, left, right):
            if not node:
                return

            ans[0] = max(ans[0], left, right)

            # Move to left child
            dfs(node.left, right + 1, 0)

            # Move to right child
            dfs(node.right, 0, left + 1)

        dfs(root, 0, 0)

        return ans[0]
