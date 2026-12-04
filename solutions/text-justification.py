# Text Justification
# https://leetcode.com/problems/text-justification/

class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:

        x = 0
        y= 0
        list1 = []
        z=0

        for i in range(0, len(words)):
            x+=len(words[i])
           
            y+=1
            if i != len(words)-1:
                if x + len(words[i+1]) + y-1 >= maxWidth:
                    list1.append(y)
                    
                    z = i+1
                    y = 0
                    x = 0
           
        list1.append(len(words)-z)

        list2= []
        m = 0
        z = 0
        remainder = 0
        spaces = 0
        for i in range(0, len(list1)):
            spaces = 1
            h= 0
            z = m 
            line1 = ""
            m += list1[i]
            for j in range (z, m):
                h += len(words[j])
            print(h)
            if (list1[i] != 1 and i != len(list1)-1):
                spaces = (maxWidth - h) // (list1[i]-1)
                remainder = (maxWidth -h) % (list1[i] - 1)
                print(remainder)
            for k in range(z, m-1):
                tempspaces = spaces
                if remainder != 0:
                    tempspaces += 1
                    remainder -=1
                line1 += words[k]
                for g in range(0, tempspaces):
                    line1 += " "
            line1 += (words[m-1])
            while len(line1) != maxWidth:
                line1 += " "
            list2.append(line1)
        return list2

           
        
           



        
            
            
        
        print(list1)
