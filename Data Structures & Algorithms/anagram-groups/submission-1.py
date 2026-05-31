class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        solution = {}

        for string in strs:
            sorted_key = "".join(sorted(string))
            if sorted_key in solution:
                # solution[sorted_key].append(string)
                solution[sorted_key].append(string)
            else:
                solution[sorted_key] = [string]
        return list(solution.values())

dd = Solution()
print(f" here we go",dd.groupAnagrams(["act","pots","tops","cat","stop","hat"]))