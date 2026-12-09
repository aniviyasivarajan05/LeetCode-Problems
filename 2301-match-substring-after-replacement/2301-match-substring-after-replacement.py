
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: List[List[str]]) -> bool:
        mp = {}

        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)

        n = len(sub)

        for i in range(len(s) - n + 1):
            match = True

            for j in range(n):
                if s[i + j] != sub[j] and s[i + j] not in mp.get(sub[j], set()):
                    match = False
                    break

            if match:
                return True

        return False
