class counter:
    def __init__(self,limit):
        self.limit=limit
        self.count=0

    def __iter__(self):
        return self
    
    def __name__(self):
        if self.count<self.limit:
            self.count=self.count+1
            return self.count
        else:
            raise StopIteration
        
c=counter(5)
print(c.__name__())
print(c.__name__())
print(c.__name__())
print(c.__name__())
print(c.__name__())
 #print(c.__name__())  