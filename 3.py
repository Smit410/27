class Pair_elements:
    def findsum(self,datastructure,sumvalue):
        lookup={}
        for i, num in enumerate(datastructure):
            if sumvalue-num in lookup:
                return(lookup[sumvalue-num],i)
            lookup[i]=num
sum=int(input("plz enter your addition: "))
t1=(10,20,30,40,50,60,70)
print("index1=%d,index2=%d",Pair_elements().findsum(t1,sum))