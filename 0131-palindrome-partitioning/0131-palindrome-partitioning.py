class Solution(object):
    def partition(self, s):
        result = []

        def solve(start, path):
            if start == len(s):
                result.append(path[:])
                return

            for end in range(start, len(s)):
                part = s[start:end + 1]

                if part == part[::-1]:
                    path.append(part)
                    solve(end + 1, path)
                    path.pop()

        solve(0, [])
        return result
        