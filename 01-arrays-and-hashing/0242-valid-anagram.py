# LeetCode 242. Valid Anagram (Easy)
# Pattern: Arrays & Hashing
# Link: https://leetcode.com/problemset/?search=Valid%20Anagram
# Time: O(n)  Memory: O(k), where k is the number of distinct characters (O(1) for lowercase English letters, O(n) for general Unicode)
# Interview review: Passed review - The solution is correct and has no syntax errors. It checks lengths first, counts the letters in both strings, and compares the two dictionaries, which is the expected idea.
# Saved: 2026-12-10

class Solution(object):
    def isAnagram(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """

        if len(s) != len(t): # first check if strings are same amount of chars
            return False

        S = {} # init 2 empty dicts/hshmaps - u can use 1
        T = {}

        for ch in s: #for each char in s, count the letters
            S[ch] = S.get(ch,0) + 1 # add 1 to dict key

        for ch in t:
            T[ch] = T.get(ch,0) + 1

        return S == T
