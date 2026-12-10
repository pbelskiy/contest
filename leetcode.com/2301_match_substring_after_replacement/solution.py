class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        d = defaultdict(set)
        for a, b in mappings:
            d[a].add(b)

        for i in range(len(s) - len(sub) + 1):
            p = s[i:i+len(sub)]
            for i in range(len(sub)):
                if sub[i] != p[i] and p[i] not in d[sub[i]]:
                    break
            else:
                return True
 
        return False

