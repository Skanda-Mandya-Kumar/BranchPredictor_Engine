#include <vector>
#include <algorithm>
#include <iostream>
class Bimodal{std::vector<int> t;public: explicit Bimodal(unsigned n):t(n,1){} bool predict(unsigned pc)const{return t[(pc>>2)&(t.size()-1)]>=2;} void update(unsigned pc,bool taken){auto &v=t[(pc>>2)&(t.size()-1)];v=std::clamp(v+(taken?1:-1),0,3);}};
int main(){Bimodal p(16);for(bool outcome:{true,true,false,true}){std::cout<<p.predict(0x100)<<' '<<outcome<<'\n';p.update(0x100,outcome);}}
