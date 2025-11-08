strs.sort(key=len)
        minwords=strs[0]
        maxwords=strs[-1]
        num=[]
        for i in range(len(minwords)-1):
            word=strs[i]
            word2=strs[i+1]
            for k in range (len(minwords)):
                if word[k]==word2[k]:
                    num.append(word[k])
                if not num:
                    return False

                
        output=num.join(",")
        return str(output)
