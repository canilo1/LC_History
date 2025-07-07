class Solution(object):
    def groupAnagrams(self, strs):
        Result = []
        returnResult = []   
        used = []  # ✅ Track indices we’ve already grouped

        # Step 1: Create a list of sorted characters for each word
        for word in strs:
            Result.append(sorted(word))

        # Step 2: Group anagrams manually
        for index, sorted_chars in enumerate(Result):
            if index in used:
                continue  # ✅ Skip already grouped words

            InsideResult = [strs[index]]  # ✅ Start a new group with the current word
            used.append(index)            # Mark as used

            for index2 in range(index + 1, len(Result)):
                if Result[index2] == sorted_chars and index2 not in used:
                    InsideResult.append(strs[index2])
                    used.append(index2)

            returnResult.append(InsideResult)  # ✅ Add the full group to result

        return returnResult
