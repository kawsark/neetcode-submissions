class Solution:

    def encode(self, strs: List[str]) -> str:
        for i in range(len(strs)):
            word = strs[i]
            strs[i] = str(len(word)) + "|" + word
        
        return "".join(strs)

    def decode(self, s: str) -> List[str]:
        res = []
        i, j = 0, 0

        while i < len(s):
            j = i
            while s[j] != '|':
                j += 1

            word_len_int = int(s[i:j])
            next_word = s[j+1:j + word_len_int + 1]
            res.append(next_word)
            i = j + word_len_int + 1
        
        return res




