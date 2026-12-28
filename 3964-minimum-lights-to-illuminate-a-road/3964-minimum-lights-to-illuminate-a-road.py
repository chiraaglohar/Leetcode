class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
        diff[n] += 1

        is_lit = 0
        seg_len = 0
        ans = 0
        for d in diff:
            is_lit += d

            if is_lit > 0:
                ans += (seg_len + 2) // 3
                seg_len = 0
            else:
                seg_len += 1

        return ans