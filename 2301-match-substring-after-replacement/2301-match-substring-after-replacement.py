class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        place = defaultdict(int)  
        for j, c in enumerate(sub):
            place[c] |= 1 << j
        fits = place.copy() 
        for old, new in mappings:
            fits[new] |= place[old]

        state, last = 0, 1 << len(sub) - 1
        for ch in s:
            state = (state << 1 | 1) & fits[ch]
            if state & last:
                return True
        return False