class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans=[-1]*len(nums2)
        st=[]
        for i in range(len(nums2)):
            while st and nums2[i]>nums2[st[-1]]:
                ans[st[-1]]=nums2[i]
                st.pop()
            st.append(i)   
        d=dict(zip(nums2,ans))
        lst=[]
        for i in nums1:
            lst.append(d[i])
        return lst    


        