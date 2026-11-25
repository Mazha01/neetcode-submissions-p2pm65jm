class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dictT = {}
        res = []
        for i in range(len(nums)):
            if nums[i] in dictT:
                dictT[nums[i]]+=1
            else:
                 dictT[nums[i]] = dictT.get(nums[i], 0)+1

        rows, cols = len(nums), 0
        matrix = [[0] * cols for _ in range(rows+1)]     

        for key, value in dictT.items():
            matrix[value].append(key)

        res = []
        count = 0

        for i in range(len(matrix)-1, 0, -1):
            for j in range (len(matrix[i])):
                res.append(matrix[i][j])
                count+=1
                if count ==k:
                    return res
                




        return res        

        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # # 1. считаем частоты
        # f_hash = {}
        # for num in nums:
        #     f_hash[num] = f_hash.get(num, 0) + 1 

        # # 2. создаем buckets
        # matrix = [[] for _ in range(len(nums) + 1)]
        # for key, value in f_hash.items():
        #     matrix[value].append(key)

        # # 3. идем с конца (макс частоты)
        # res = []
        # for i in range(len(matrix) - 1, 0, -1):
        #     for num in matrix[i]:
        #         res.append(num)
        #         if len(res) == k:
        #             return res

        # return res