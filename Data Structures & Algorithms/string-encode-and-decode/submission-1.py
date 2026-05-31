class Solution:
    def encode(self, strs: list[str]) -> str:
        encoded = []
        for st in strs:
            encoded.append(f"{len(st)}#{st}")
        return "".join(encoded)

    def decode(self, s: str) -> list[str]:
        decoded_list = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j += 1

            length = int(s[i:j])
            j += 1
            decoded_list.append(s[j:j + length])
            i = j + length

        return decoded_list