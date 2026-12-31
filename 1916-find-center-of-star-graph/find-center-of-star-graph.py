class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        # Center is the common node between the first two edges
        return edges[0][0] if edges[0][0] in edges[1] else edges[0][1]   