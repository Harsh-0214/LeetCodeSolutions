# LeetCode 347. Top K Frequent Elements (Medium)
# Pattern: Arrays & Hashing
# Link: https://leetcode.com/problemset/?search=Top%20K%20Frequent%20Elements
# Time: O(n)  Memory: O(n)
# Interview review: Passed review - Correct bucket-sort solution that runs in linear time and has no syntax errors. It is a different approach from the Counter-and-take-top-k idea, but it is a valid and arguably faster one.
# Saved: 2026-12-11

class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        count ={} #init hash
        for num in nums: #for each number in the given array
            count[num] = count.get(num, 0) + 1 # add the number and its freq
        
        buckets = [[] for _ in range(len(nums)+1)] # create a bucket as big as the array of nums

        for num, freq in count.items(): # read the hashmap, num and frequency
            buckets[freq].append(num) # add the number to the amount of times it shows up,

        result=[] #add a new array to display our final result

        for freq in range(len(buckets) -1, 0 , -1): # read the bucket backwards so we can see the most freq numbers first
            for num in buckets[freq]: #read the list of numbers in each number freqq slot
                result.append(num) # add those numbers into results
                if len(result) == k: # once the results array is the same size of k, we find the k most frequent numbers
                    return result
