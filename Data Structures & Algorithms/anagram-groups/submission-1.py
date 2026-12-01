class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        grp = {}
        for item in strs:
            s = "".join(sorted(item))
            if s not in grp:
                grp[s] = [item]
            else:
                grp[s].append(item)
        # print(grp)
        return list(grp.values())