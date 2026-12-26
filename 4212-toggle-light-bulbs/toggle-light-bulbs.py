class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        ans = set()

        for i in bulbs :
            if i in ans :
                ans.remove(i)
            else:
                ans.add(i)
        return sorted(list(ans))