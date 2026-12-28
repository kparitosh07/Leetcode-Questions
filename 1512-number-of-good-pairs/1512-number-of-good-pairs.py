class Solution(object):
    def numIdenticalPairs(self, nums):
        freq = {}
        ans = 0
        for i in nums:
            if i in freq:
                ans += freq[i]
                freq[i]+=1
            else:
                freq[i]=1
        return ans

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna