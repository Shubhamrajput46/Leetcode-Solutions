class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        graph = {}

        for old, new in mappings:
            if old not in graph:
                graph[old] = set()

            graph[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            j = 0

            while j < m:
                s_char = s[i + j]
                sub_char = sub[j]

                if s_char == sub_char:
                    j += 1
                    continue

                if sub_char in graph and s_char in graph[sub_char]:
                    j += 1
                    continue

                break

            if j == m:
                return True

        return False
        