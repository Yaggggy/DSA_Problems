class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        u1, v1 = edges[0]
        return u1 if u1 in edges[1] else v1