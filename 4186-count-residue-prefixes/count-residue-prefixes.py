class Solution:
    def residuePrefixes(self, s: str) -> int:
        seen = set()
        count = 0

        for length, ch in enumerate(s, start = 1):
            seen.add(ch)
            if len(seen) >= 3:
                break
            if len(seen) == length % 3:
                count += 1
        return count