class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0
        maxLength = 0
        length = 0
        st = set()

        while l < len(s):
            while r < len(s) and s[r] not in st:
                st.add(s[r])
                length+=1
                r+=1
            maxLength = max(maxLength, length)    
            st.discard(s[l])
            length-=1
            l+=1   

        return  maxLength   





        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        # new_set = set()
        # max_count=0
        # l = 0
        # r = 0
        # count = 0
        # max_count = 0
        # while l < len(s):
        #     while r < len(s) and s[r] not in new_set:
        #         new_set.add(s[r])
        #         count+=1
        #         r+=1
        #     max_count = max(max_count, count)
        #     new_set.discard(s[l])
        #     l+=1
        #     count-=1
        # return max_count   
              