# LeetCode 217. Contains Duplicate (Easy)
# Pattern: Arrays & Hashing
# Link: https://leetcode.com/problemset/?search=Contains%20Duplicate
# Time: O(n)  Memory: O(n)
# Interview review: Passed review - Correct and clean solution that uses the set-based approach exactly as intended. No syntax errors, and it handles the edge cases properly.
# Saved: 2026-12-10

class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        #given int array[nums]
        hashset = set() #hashset to input values in O(1)
        for n in nums: #iterate through array
            if n in hashset: # check if array value is in the hashset
                return True
            hashset.add(n) #add the value in the hashset
        return False
