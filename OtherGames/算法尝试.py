def findContentChildren(g, s):
    """
    :type g: List[int]
    :type s: List[int]
    :rtype: int
    """
    g.sort
    s.sort
    j, ans, lon = 0, 0, len(s)
    for i in range(len(g)):
        if j >= lon:
            return ans
        if s[j] >= g[i]:
            j += 1
        else:
            while s[j] < g[i]:
                j += 1
                if j >= lon:
                    return ans
        ans += 1
    return ans
print(findContentChildren([10, 9, 8, 7],[1,1]))