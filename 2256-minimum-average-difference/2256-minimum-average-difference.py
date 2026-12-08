class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n = len(nums)
        right_sum = sum(nums)
        left_sum = 0
        min_diff = float('inf')
        best_index = 0

        for i in range(n):
            left_sum += nums[i]
            right_sum -= nums[i]

            left_avg = left_sum // (i + 1)
            right_avg = 0 if i == n - 1 else right_sum // (n - 1 - i)
            diff = abs(left_avg - right_avg)

            if diff < min_diff:
                min_diff = diff
                best_index = i

        return best_index