# LeetCode 1. Two Sum (Easy)
# Pattern: Arrays & Hashing
# Link: https://leetcode.com/problemset/?search=Two%20Sum
# Interview review: Not reviewed
# Saved: 2026-12-10

class Solution(object):
    def twoSum(self, nums, target): #ARRAY AND HASHMAP PROBLEM
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        prevMap = {} # value : index

        for i, n in enumerate(nums): # for each index in nums track the corresponding value.
            diff = target - n # difference = target number - n
            if diff in prevMap: # if the diff is in the hashmap,
                return [prevMap[diff], i] # return the pair of indices.
            prevMap[n]=i # update the hashmap
        return


        # Time complexity - O(n)
        # Space Complexity - O(n)
