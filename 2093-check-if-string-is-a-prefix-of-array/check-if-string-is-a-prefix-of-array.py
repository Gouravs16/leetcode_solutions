class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = ""
        target_len = len(s)

        for word in words:
            prefix += word
            if len(prefix) == target_len:
                return prefix == s
            if len(prefix) > target_len:
                return False

        return False