class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
         # If lengths are different, they cannot be anagrams
        if len(s) != len(t):
            return False

        # Create two empty dictionaries
        countS = {}
        countT = {}

        # Loop through each index of the strings
        for i in range(len(s)):

            # Count how many times each letter appears in s
            countS[s[i]] = 1 + countS.get(s[i], 0)

            # Count how many times each letter appears in t
            countT[t[i]] = 1 + countT.get(t[i], 0)

        # Compare the two dictionaries
        return countS == countT
        