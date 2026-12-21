class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        n = len(nums)

        def calc(is_max: bool) -> int:
            st = []
            res = 0
            for i in range(n + 1):
                while st and (i == n or (nums[st[-1]] <= nums[i] if is_max else nums[st[-1]] >= nums[i])):
                    j = st.pop()
                    left = st[-1] if st else -1
                    res += nums[j] * (j - left) * (i - j)
                st.append(i)
            return res

        return calc(True) - calc(False)