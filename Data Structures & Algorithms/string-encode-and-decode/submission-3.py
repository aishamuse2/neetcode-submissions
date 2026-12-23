from typing import List
class Solution:

    def encode(self, strs: List[str]) -> str:

     parts = []

     for word in strs:
        parts.append(f"{len(word)}#{word}")

     return "".join(parts)

    def decode(self, s: str) -> List[str]:
        result = []

        while s:
            separator = s.index("#")
            length = int(s[:separator])
            start = separator + 1
            end = start + length

            result.append(s[start:end])
            s = s[end:]

        return result

#bruteforce