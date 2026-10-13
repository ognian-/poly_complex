#include <vector>
#include <cstdint>
#include <iostream>
#include <bit>
#include <algorithm>
#include <unordered_map>
#include <string>
using U=uint64_t;
struct C{U p,n;int lo,hi;bool operator<(const C&o)const{return std::tie(p,n,lo,hi)<std::tie(o.p,o.n,o.lo,o.hi);}};
std::unordered_map<std::string,U> memo;U nodes=0;int N;
U solve(std::vector<C> cs,U vars){++nodes;U on=0,off=0;
while(true){U fon=0,foff=0;std::vector<C> next;
for(auto c:cs){int shift=std::popcount(c.p&on)-std::popcount(c.n&on);c.lo-=shift;c.hi-=shift;c.p&=~(on|off);c.n&=~(on|off);int low=-std::popcount(c.n),high=std::popcount(c.p);if(c.hi<low||c.lo>high)return 0;c.lo=std::max(c.lo,low);c.hi=std::min(c.hi,high);if(c.lo==low&&c.hi==high)continue;if(c.lo==high){fon|=c.p;foff|=c.n;}if(c.hi==low){fon|=c.n;foff|=c.p;}next.push_back(c);}
vars&=~(on|off);cs=next;if(fon&foff)return 0;on=fon;off=foff;if(!(on|off))break;}
U used=0;for(auto c:cs)used|=c.p|c.n;U factor=1ULL<<std::popcount(vars&~used);vars=used;if(!vars)return factor;
// Factor exact independent blocks after propagation.
std::vector<U> blocks;U todo=vars;while(todo){U b=todo&-todo;while(true){U z=b;for(auto c:cs)if((c.p|c.n)&b)z|=c.p|c.n;if(z==b)break;b=z;}blocks.push_back(b);todo&=~b;}
if(blocks.size()>1){U z=factor;for(U b:blocks){std::vector<C> cc;for(auto c:cs)if((c.p|c.n)&b)cc.push_back(c);z*=solve(cc,b);}return z;}
std::sort(cs.begin(),cs.end());std::string key;for(auto c:cs){key.append((char*)&c.p,8);key.append((char*)&c.n,8);key.append((char*)&c.lo,4);key.append((char*)&c.hi,4);}if(auto it=memo.find(key);it!=memo.end())return factor*it->second;
int best=-1,score=-1;for(int i=0;i<N;i++)if(vars>>i&1){int v=0;for(auto c:cs)if((c.p|c.n)>>i&1)v+=100/std::popcount(c.p|c.n);if(v>=score){score=v;best=i;}}
U bit=1ULL<<best;auto c0=cs,c1=cs;c0.push_back({bit,0,0,0});c1.push_back({bit,0,1,1});U out=solve(c0,vars)+solve(c1,vars);if(memo.size()<1500000)memo.emplace(key,out);return factor*out;}
int main(){int K;std::cin>>N>>K;std::vector<C> cs;for(int i=0;i<K;i++){C c;std::cin>>c.p>>c.n>>c.lo>>c.hi;cs.push_back(c);}std::cout<<solve(cs,(1ULL<<N)-1)<<" nodes "<<nodes<<" cache "<<memo.size()<<"\n";}
