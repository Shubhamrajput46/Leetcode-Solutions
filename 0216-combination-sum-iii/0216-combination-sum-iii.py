class Solution(object):
    def combinationSum3(self, k, n):
        result = []

        def solve(start, path, total):
            if len(path) == k:
                if total == n:
                    result.append(path[:])
                return

            for num in range(start, 10):
                if total + num > n:
                    break

                path.append(num)
                solve(num + 1, path, total + num)
                path.pop()

        solve(1, [], 0)
        return result

        