class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sash = defaultdict(int)
        tash = defaultdict(int)


        for l in s:
            sash[l] += 1

        for L in t:
            tash[L] += 1

        if sash == tash:
            return True
        return False               