class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        if t == "": return ""

        window = defaultdict(int)
        T = Counter(t)
        have = 0
        need = len(T)
        res, resLen = [-1, -1], float("infinity")

        l = 0

        for r in range(len(s)):
            c = s[r]
            window[c] += 1

            if c in T and window[c] == T[c]:
                have += 1


            while have == need:
                if (r - l + 1) < resLen:
                    res = [l,r]
                    resLen = (r - l + 1)

                window[s[l]] -= 1
                if s[l] in T and window[s[l]] < T[s[l]]:
                    have -= 1
                l += 1        
        l,r = res
        return s[l:r+1] if resLen != float("infinity") else ""







