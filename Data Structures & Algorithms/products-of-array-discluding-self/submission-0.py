class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        pre = []
        post = []
        
        product = 1
        for i in range(len(nums)):
            pre.append(product)
            product *= nums[i]

        product = 1
        for j in range(len(nums) -1, -1, -1):
            post.append(product)
            product *= nums[j]

        post = post[::-1]

        for k in range(len(nums)):
            result.append(pre[k]*post[k])
        return result


        
            

        

            

       