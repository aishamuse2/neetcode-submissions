from typing import List

class Solution:

    def encode(self, strs: List[str]) -> str:

        parts = []

        for word in strs:
            parts.append(f"{len(word)}#{word}")

        return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0

        while i < len(s):
            separator = s.index("#", i)
            length = int(s[i:separator])
            start = separator + 1
            end = start + length

            result.append(s[start:end])
            i = end

        return result

    #optimal solution
