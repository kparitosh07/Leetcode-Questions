class Solution:
    def isPalindrome(self, s: str) -> bool:
        p = "".join(c.lower() for c in s if c.isalnum())
        return p==p[::-1]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna