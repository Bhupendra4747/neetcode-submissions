class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        freq_arr = defaultdict(list)

        for word in strs:
            temp = [0]*26
            for c in word:
                temp[ord(c) - ord('a')] += 1
            freq_arr[tuple(temp)].append(word)
        return list(freq_arr.values())

