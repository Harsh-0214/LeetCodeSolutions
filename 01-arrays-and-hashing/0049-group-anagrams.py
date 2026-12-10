# LeetCode 49. Group Anagrams (Medium)
# Pattern: Arrays & Hashing
# Link: https://leetcode.com/problemset/?search=Group%20Anagrams
# Time: O(n * k), where n is the number of words and k is the length of the longest word  Memory: O(n * k) for the dictionary keys and stored words in the output
# Interview review: Passed review - The solution is correct and has no syntax errors. It uses a 26-slot letter-count tuple as the dictionary key instead of the sorted word, which is a valid and slightly faster variant of the expected idea.
# Saved: 2026-12-10

# defaultdict is a dictionary that creates a missing value for you (here, an empty list).
from collections import defaultdict

class Solution(object):
    def groupAnagrams(self, strs):
        # res maps: letter-count pattern -> list of words with that pattern.
        # defaultdict(list) means a new key automatically starts as an empty list [].
        res = defaultdict(list)

        # Look at one word at a time.
        for s in strs:
            # A tally of 26 zeros: one slot per letter a-z. Slot 0 is "a", slot 1 is "b", ... slot 25 is "z".
            count = [0] * 26

            # Look at each letter of the word.
            for c in s:
                # ord(c) turns a letter into its number code. ord("a") is 97, ord("b") is 98, etc.
                # ord(c) - ord("a") gives its slot: "a" -> 0, "b" -> 1, "e" -> 4, "t" -> 19.
                # += 1 adds one to that letter's tally.
                count[ord(c) - ord("a")] += 1

            # Turn the tally into a tuple, because a list can't be a dictionary key but a tuple can.
            # Then add this word to the group that has the same tally.
            res[tuple(count)].append(s)

        # res.values() are the groups. list(...) turns them into the list of lists the problem wants.
        return list(res.values())
