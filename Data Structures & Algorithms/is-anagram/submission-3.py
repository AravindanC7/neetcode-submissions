class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dicts = {}
        dictt = {}
        for x in s:
            dicts[x]=dicts.get(x,0)+1
        for y in t :
            dictt[y]=dictt.get(y,0)+1
        if dictt == dicts:
            return True
        else:
            return False



        