class Solution(object):
    def reverseWords(self, s):
        """
        :type s: str
        :rtype: str
        """
        words = s.split()
        #print(words)
        reversed_words=[]
        for i in range(len(words)-1,-1,-1):
            reversed_words.append(words[i])
        #print(reversed_words)
        return " ".join(reversed_words)

sol = Solution()
output = sol.reverseWords("  i love you")
print(output)
