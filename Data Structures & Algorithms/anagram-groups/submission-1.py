class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana_list = defaultdict(list)

        for s in strs:
            freq_arr = [0]*26
            for c in s:
                ind = ord(c) - ord('a')
                freq_arr[ind] += 1

            ana_list[tuple(freq_arr)].append(s)

        return [value for value in ana_list.values()]
        