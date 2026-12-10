class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        st=[]
        ans=[0]*len(temperatures)
        for i in range(len(temperatures)):

            while st and temperatures[i]>temperatures[st[-1]]:
               ans[st[-1]]=i-st[-1]
               st.pop()
            st.append(i)
        return ans    
        