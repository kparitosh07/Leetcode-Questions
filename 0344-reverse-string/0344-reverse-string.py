class Solution(object):
    def reverseString(self, s):
        ptr = s.copy()

        for i in range(len(s)):
            s[i] = ptr[len(s) - 1 - i]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna