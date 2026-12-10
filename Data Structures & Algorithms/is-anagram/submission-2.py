#
class Solution:
    def isAnagram(self, s, t) -> bool:
        if len(s) != len(t):
            return False
        counter_s = {}
        counter_t = {}
        for ch in s:
            counter_s[ch] = counter_s.get(ch, 0) + 1;
        for ch in t:
            counter_t[ch] = counter_t.get(ch, 0) + 1;
        return counter_s == counter_t


        