class Solution(object):
    def maxArea(self, height):
        R=0
        l=0
        r=len(height)-1
        for i in range(len(height)):
            dis=r-l
            a=dis* min(height[l],height[r])
            if R<a:
                R=a
            if height[l]<height[r]:
                l+=1
            else: r-=1
        return R

        """
        :type height: List[int]
        :rtype: int
        """
        