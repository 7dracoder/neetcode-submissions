class Solution:
    '''
Understand: need the same string as input as ouput but should go through a process of encoding the string and then decoding it
what are the return statement will lookm for the encode function? and the decode?
Plan: to encode i need to change the list of string to a single string and to decode needs to chnage it back as it was.
will use enumerate to index the each string in list, then will decode it to the original using the same dictionary. 
    '''
    def encode(self, strs: List[str]) -> str:
        string = ''
        for i in strs:
            string += (str(len(i))+"#"+i)
        return string
    def decode(self, s: str) -> List[str]:
        head = 0
        list_str = []
        while head < len(s):
            separator = head
            while s[separator] != '#':
                separator += 1
            length = int(s[head:separator])
            list_str.append(s[separator+1:length + separator+ 1])
            head = length + separator + 1
        return list_str