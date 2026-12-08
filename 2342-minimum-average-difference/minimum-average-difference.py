class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        leftSum = 0
        rightSum = sum(nums)

        minAvgDiff = float('inf')
        ans = 0

        for i in range(n):
            leftSum += nums[i]
            rightSum -= nums[i]

            if i == n - 1:
                avgDiff = leftSum // (i + 1)
            else:
                avgDiff = abs(
                    (leftSum // (i + 1)) -
                    (rightSum // (n - i - 1))
                )

            if avgDiff < minAvgDiff:
                minAvgDiff = avgDiff
                ans = i

        return ans