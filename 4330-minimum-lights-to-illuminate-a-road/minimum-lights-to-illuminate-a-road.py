class Solution:
    def minLights(self, lights):
        n = len(lights)
        glow = [0]*n

        ln = -1
        for i in range(n):
            if lights[i] > 0:
                ln = max(ln,i+lights[i])
            if i <= ln:
                glow[i] = 1

        ln = n
        for i in range(n-1,-1,-1):
            if lights[i] > 0:
                ln = min(ln,i-lights[i])
            if i >= ln:
                glow[i] = 1

        cnt = 0
        i = 0
        while i < n:
            if glow[i] == 1:
                i += 1
            else:
                cnt += 1
                i += 3

        return cnt