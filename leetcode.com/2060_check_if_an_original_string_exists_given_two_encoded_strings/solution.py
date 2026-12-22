class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:

        @cache
        def dfs(i, j, d):
            if i == len(s1) and j == len(s2):
                return d == 0

            n = ''
            k = 0
            while i + k < len(s1) and s1[i + k].isdigit():
                n += s1[i + k]
                k += 1
                if dfs(i + k, j, d + int(n)):
                    return True
            # цикл по цифрам раскрылся, но ничего не подошло
            if k > 0:
                return False

            n = ''
            k = 0
            while j + k < len(s2) and s2[j + k].isdigit():
                n += s2[j + k]
                k += 1
                if dfs(i, j + k, d - int(n)):
                    return True
            # цикл по цифрам раскрылся, но ничего не подошло
            if k > 0:
                return False

            if d < 0 and i < len(s1):
                return dfs(i + 1, j, d + 1)

            if d > 0 and j < len(s2):
                return dfs(i, j + 1, d - 1)

            if i < len(s1) and j < len(s2) and s1[i] == s2[j]:
                return dfs(i + 1, j + 1, d)

            return False

        return dfs(0, 0, 0)

