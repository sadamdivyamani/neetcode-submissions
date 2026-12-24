class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str=''
        for i in strs:
            encoded_str+=''.join(str(len(i))+'#'+i)
        return encoded_str

    def decode(self, s: str) -> List[str]:
        result=[]
        i=0
        while i<len(s):
            j=i
            while s[j]!='#':
                j+=1
            len_word=int(s[i:j])
            start=j+1
            end=start+len_word
            result.append(s[start:end])
            i=end  
        return result
            



