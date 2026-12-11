# LeetCode 238. Product of Array Except Self (Medium)
# Pattern: Arrays & Hashing
# Link: https://leetcode.com/problemset/?search=Product%20of%20Array%20Except%20Self
# Time: O(n)  Memory: O(1) extra space, not counting the output array (O(n) including it)
# Interview review: Passed review - Correct two-pass prefix/postfix solution with no syntax errors. It runs in linear time and uses no extra space beyond the output array, which is the optimal approach.
# Saved: 2026-12-11

class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        #givens:
        #array - nums
        
        #what they want from me
        # an array - answer
            #answer[i] == the product of all the elements of nums except nums[i]
        
        #thought process
        # read through nums
        # for each number, multiply all the other numbers, and put it in answer array
            #how do i skip the number without messing things up?
             # continue
            #how do i multiply them without ending the full loop or adding another loop and increasing the time complexity
        # what if for each number, i add nums[i] into a hashmap as a key and then the rest of the indexes as values.
            #but wouldnt that still require a nested for loop? cuz when i get to the next index i have to go to the index before it


        #claudes "help"
        # 1. split the problem into 2 halves, left and right
            # multiple everything on the left of nums[i] x everything on the right of nums[i]

        result = [1] * (len(nums)) # init every result value with 1
        prefix = 1 #make the prefix the invisible 1
        for i in range(len(nums)): # for index in range length of nums
            result[i] = prefix # result index = the prefix
            prefix *=nums[i] # new prefix is the old one multiplied by the number were on
        postfix = 1 # initialized the postfix as the invisible 1
        for i in range(len(nums) -1, -1, -1): # backtrack through nums
            result[i] *= postfix # multiply the postfix with the prefix affected values in result
            postfix *= nums[i] # make the new postfix
        return result #return the result array after multiplying left and right sides for each
