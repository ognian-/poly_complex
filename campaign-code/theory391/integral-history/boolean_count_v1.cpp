#include <vector>
#include <cstdint>
#include <iostream>
#include <bit>
struct C {uint64_t p,n; int lo,hi;};
int N; std::vector<C> cons;
uint64_t nodes=0,leaves=0;
uint64_t solve(uint64_t on,uint64_t off){
 ++nodes;
 while(true){
  uint64_t forceon=0,forceoff=0,used=on|off;
  for(auto c:cons){
   auto pp=c.p&~used,nn=c.n&~used;
   int base=std::popcount(c.p&on)-std::popcount(c.n&on);
   int low=base-std::popcount(nn),high=base+std::popcount(pp);
   if(high<c.lo||low>c.hi)return 0;
   if(high==c.lo){forceon|=pp;forceoff|=nn;}
   if(low==c.hi){forceoff|=pp;forceon|=nn;}
  }
  if(forceon&forceoff)return 0;
  if(!(forceon|forceoff))break;
  on|=forceon;off|=forceoff;
 }
 auto used=on|off;if(std::popcount(used)==N){++leaves;return 1;}
 int best=-1,score=-1;
 for(int k=0;k<N;++k)if(!(used>>k&1)){int q=0;for(auto c:cons)if((c.p|c.n)>>k&1)q+=100/(1+std::popcount((c.p|c.n)&~used));if(q>score){score=q;best=k;}}
 return solve(on|(1ULL<<best),off)+solve(on,off|(1ULL<<best));
}
int main(){int K;std::cin>>N>>K;if(N<0||N>60||K<0||K>10000)return 2;for(int i=0;i<K;++i){C c;std::cin>>c.p>>c.n>>c.lo>>c.hi;cons.push_back(c);} auto total=solve(0,0);std::cout<<total<<" nodes "<<nodes<<" leaves "<<leaves<<"\n";}
