class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            length = len(s)
            length_enc = f"{length:03d}{s}"
            # print(length_enc)
            encoded.append(length_enc)
        return "".join(encoded)


    def decode(self, s: str) -> List[str]:
        # print(s)
        idx = 0
        decoded = []
        while idx < len(s):
            # read first 3 char:
            num = s[idx:idx+3]
            # print(num)
            word_len = int(num)
            word = s[idx+3: idx+3+word_len]
            # print(word)
            decoded.append(word)
            idx = idx + 3 + word_len
        return decoded
