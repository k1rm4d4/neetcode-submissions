class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grp = {}
        for item in strs:
            sitem = sorted(item)
            # print(sitem)
            sstr = "".join(sitem) # sorted string!
            if sstr in grp:
                grp[sstr].append(item)
            else:
                grp[sstr] = [item]
        # print(grp)
        return list(grp.values())