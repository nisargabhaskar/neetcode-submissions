class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ''
        for s in strs:
            n = len(s)
            encoded_string = encoded_string + '#' + str(n) +'#' + s
        return encoded_string

    def decode(self, s: str) -> List[str]:
        i = 0 
        decoded_strs = []
        print(len(s),s)
        while i < len(s):
            if s[i] == '#':
                j = i + 1 
                num = ''
                while j< len(s) and s[j]!= '#':
                    num += s[j]
                    j += 1
                n = int(num)
                print(i,j,n)
                decoded_strs.append(s[j+1:j+1+n])
                i = j + n + 1
                print(i)
            else:
                i += 1

        return decoded_strs
