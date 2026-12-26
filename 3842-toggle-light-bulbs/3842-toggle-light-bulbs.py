class Solution:
    def toggleLightBulbs(self, bulbs: List[int]) -> List[int]:
        on = [False] * 101
        ans = []
        for bulb in bulbs:
            on[bulb] = not on[bulb]
        for i in range(1, 101):
            if on[i]:
                ans.append(i)
        return ans