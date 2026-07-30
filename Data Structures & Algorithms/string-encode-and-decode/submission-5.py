class Solution:
    CHAR_SET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
    BASE_N = 62

    def encode(self, strs: List[str]) -> str:
        if not strs:
            return "EMPTY_LIST"
        return ".".join(strs)


    def decode(self, s: str) -> List[str]:
        if s == "EMPTY_LIST":
            return []
        return s.split(".")