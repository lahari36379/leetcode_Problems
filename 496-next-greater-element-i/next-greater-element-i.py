class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        st=[]
        d={}
        for i in nums2:
            while st and i>st[-1]:
                d[st[-1]]=i #key=st[-1]
                st.pop()    #value=i
            st.append(i)    #d[key]=value then pop
        for i in st:
            d[i]=-1
        #print(d)  
        lst=[]
        for i in nums1:
            lst.append(d[i])
        return lst         