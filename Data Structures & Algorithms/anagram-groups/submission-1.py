from collections import defaultdict
from typing import List

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = defaultdict(list)

        for word in strs:
            counts = [0] * 26

            for letter in word:
                index = ord(letter) - ord("a")
                counts[index] += 1

            key = tuple(counts)
            groups[key].append(word)

        return list(groups.values())

    #optimal solution just commited look over 
        

