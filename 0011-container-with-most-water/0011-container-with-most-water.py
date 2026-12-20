class Solution(object):
    def maxArea(self, height):
        R=0
        l=0
        r=len(height)-1
        while l<r:
            a=(r-l)* min(height[l],height[r])
            R=max(R,a)
            if height[l]<height[r]:
                l+=1
            else: r-=1
        return R

        """
        :type height: List[int]
        :rtype: int
        """
        