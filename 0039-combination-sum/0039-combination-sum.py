class Solution(object):
    def combinationSum(self, candidates, target):
        ans=[]
        
        def backtracing(start,path,remaining):
            if remaining==0:
                ans.append(path[:])
                return
            
            for i in range(start,len(candidates)):
                num=candidates[i]
                if num>remaining:
                    continue
                path.append(num)
                backtracing(i,path,remaining-num)
                path.pop()
        candidates.sort()
        backtracing(0,[],target)
        return ans
        