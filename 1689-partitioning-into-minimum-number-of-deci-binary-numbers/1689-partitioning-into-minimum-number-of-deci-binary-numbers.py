class Solution:
    def minPartitions(self, n: str) -> int:
        ans = 0
        for i in n:
            if int(i)>ans:
                ans = int(i)
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna