class Solution:
    def concatWithReverse(self, nums: list[int]) -> list[int]:
        s = nums + nums[::-1]
        return s

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna