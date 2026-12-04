class Bimodal:
    def __init__(self, entries=1024):
        if entries<1 or entries & (entries-1): raise ValueError("power of two required")
        self.table=[1]*entries
    def predict(self, pc):
        return self.table[(pc>>2)&(len(self.table)-1)]>=2
    def update(self, pc, taken):
        i=(pc>>2)&(len(self.table)-1)
        self.table[i]=max(0,min(3,self.table[i]+(1 if taken else -1)))
