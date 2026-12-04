from model import Bimodal
p=Bimodal(16)
for outcome in [True,True,False,True]:
    print(p.predict(0x100),outcome)
    p.update(0x100,outcome)
