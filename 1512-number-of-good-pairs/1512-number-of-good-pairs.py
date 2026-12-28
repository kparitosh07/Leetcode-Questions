class Solution(object):
    def numIdenticalPairs(self, nums):
        ans = 0
        for i in set(nums):
            n = nums.count(i)
            ans += n*(n-1)//2

        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna