class Solution(object):
    def combinationSum2(self, candidates, target):
        candidates.sort()
        result=[]

        def back(start,path,remaining):
            if remaining==0:
                result.append(path[:])
                return
            for i in range(start,len(candidates)):
                #same level par duplicate ko skip karna 
                if i>start and candidates[i]==candidates[i-1]:
                    continue
                if candidates[i]>remaining:
                    break
                path.append(candidates[i])

                # i+1 har bar element keval ek baar hi use kar skte hai
                back(i+1,path,remaining-candidates[i])
                path.pop()

                
        back(0,[],target)
        return result

        