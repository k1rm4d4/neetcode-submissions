# https://neetcode.io/problems/string-encode-and-decode
from typing import List

MAX_UNICODE = 1114111
SEPARATOR = ">"


class Solution:
    encoded = ""

    def encode(self, strs: List[str]) -> str:
        if not strs:
            self.encoded = ""
        enc_str = ""
        for word in strs:
            for l in word:
                full_unicode = self.unicode_encode_full(l)
                # print(full_unicode)
                enc_str += full_unicode
            enc_str += self.unicode_encode_full(SEPARATOR)
        # print(enc_str)
        self.encoded = enc_str
        return enc_str

    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        start = 0
        wlist = []
        word = ""
        for i in range(7, len(s), 7):
            char = self.unicode_decode(int(s[start:i], base=10))
            # print(i, len(s), (s[start: i]), char)
            start = i
            if char == SEPARATOR:
                # print(word)
                # word += char
                wlist.append(word)
                word = ""
                continue
            word += char
        wlist.append(word)
        return wlist

    def digit_len(self, number: int) -> int:
        if number == 0:
            return 1
        digit_len = 0
        while number != 0:
            digit_len += 1
            number = int(number / 10)

        return digit_len

    def unicode_encode_full(self, char: str):
        max_uni_code = self.digit_len(MAX_UNICODE)
        unicode_len = self.digit_len(ord(char))
        num_zeros = max_uni_code - unicode_len
        full_unicode = "0" * num_zeros + str(ord(char))
        # print(ord(" "), unicode_len, num_zeros, full_unicode)
        return full_unicode

    def unicode_decode(self, unicode_num: int) -> str:
        return chr(unicode_num)