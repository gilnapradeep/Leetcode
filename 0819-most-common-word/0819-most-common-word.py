class Solution(object):
    def mostCommonWord(self, paragraph, banned):
        """
        :type paragraph: str
        :type banned: List[str]
        :rtype: str
        """
        words = re.findall(r'\w+', paragraph.lower())

        count = Counter(words)

        for word in banned:
            count.pop(word, None)

        return count.most_common(1)[0][0]
