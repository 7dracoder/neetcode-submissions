class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

# Understand: need to group up the same letter count of words at one and others in the different group of same letters
# Plan: sort the list and then match them up from the orginal string into group
# Implement: sort first then store it in the other; then matchn the index of both and give the output!

        group = {}
        for word in strs:
            keys = "".join(sorted(word))
            if keys not in group:
                group[keys] = []
            # group[keys].append(word)
            group[keys] += [word]
        return list(group.values())

            