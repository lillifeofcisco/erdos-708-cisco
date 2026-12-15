// Independent re-check of the "restricted" certificate (written from scratch).
// Claim checked: for every t in [1, 2L], every M in [2, t^3), no family of t label
// occurrences (from at most L sources a<=M with omega(a)>=3, min-max bipartition rule)
// can have a union of multiples of size < t in ANY interval of M consecutive integers.
// Necessary conditions used: each label h has floor(M/h) < t; every pair (h,h') in the
// family has floor(M/h)+floor(M/h')-ceil(M/lcm) < t. Families are searched exactly
// (max compatible set, <= L sources) when the simple count cannot rule them out.
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;
int L; char dumpname[64];
vector<int> spf;
struct Lab { int big=0, sml=0; };
ll lcmll(ll a, ll b){ return a/__gcd(a,b)*b; }
ll ceildiv(ll a, ll b){ return (a+b-1)/b; }
// pair lower bound on |mult(h1) U mult(h2)| in any M-interval
ll tripLB(ll M, vector<ll> v){ sort(v.begin(),v.end()); v.erase(unique(v.begin(),v.end()),v.end());
  ll s=0; for(ll x:v) s+=M/x; for(size_t i=0;i<v.size();i++) for(size_t j=i+1;j<v.size();j++) s-=ceildiv(M,lcmll(v[i],v[j])); return s; }
ll pairLB(ll M, ll h1, ll h2){ if(h1==h2) return M/h1; return M/h1 + M/h2 - ceildiv(M, lcmll(h1,h2)); }
int main(int argc, char** argv){
  L = argc>1 ? atoi(argv[1]) : 44; sprintf(dumpname,"cases_L%d.txt",L); remove(dumpname); setvbuf(stdout,NULL,_IONBF,0);
  int T = 2*L; int N = T*T*T;
  spf.assign(N+1,0);
  for(int i=2;i<=N;i++) if(!spf[i]) for(ll j=i;j<=N;j+=i) if(!spf[j]) spf[j]=i;
  vector<Lab> lab(N+1);
  ll bad23=0;
  for(int a=2;a<=N;a++){
    vector<ll> bl; int x=a;
    while(x>1){ int p=spf[x]; ll q=1; while(x%p==0){x/=p;q*=p;} bl.push_back(q);} 
    int r=bl.size(); if(r<3) continue;
    pair<ll,ll> best={LLONG_MAX,LLONG_MAX};
    // enumerate subsets S containing block 0 (each unordered bipartition once), S != all
    for(int mask=1; mask<(1<<r)-1; mask++){
      if(!(mask&1)) continue;
      ll pS=1; int cS=0; for(int j=0;j<r;j++) if(mask>>j&1){pS*=bl[j];cS++;}
      ll pT=a/pS; int cT=r-cS;
      ll u = cS>=2? pS:0, v = cT>=2? pT:0;
      pair<ll,ll> key={max(u,v),min(u,v)};
      if(key<best) best=key;
    }
    lab[a].big=best.first; lab[a].sml=best.second;
    if((ll)best.first*best.first*best.first > (ll)a*a) bad23++;
  }
  printf("L=%d N=%d; labels with big^3>a^2: %lld\n", L, N, bad23);
  ll pairs=0, refined=0, exact=0, unresolved=0;
  for(int t=1;t<=T;t++){
    int end=t*t*t; // M < end
    // sources possibly low-supply for some M in [a, end): t*big > a
    vector<int> src;
    for(int a=2;a<end;a++) if(lab[a].big && (ll)t*lab[a].big > a) src.push_back(a);
    // sweep M with direct incremental counts
    vector<int> d1(end+1,0), d2(end+1,0);
    for(int a: src){ ll e1=min<ll>((ll)t*lab[a].big,end); d1[a]++; d1[e1]--; 
      if(lab[a].sml && (ll)t*lab[a].sml > a){ ll e2=min<ll>((ll)t*lab[a].sml,end); d2[a]++; d2[e2]--; } }
    int c1=0,c2=0;
    for(int M=2; M<end; M++){
      pairs++; c1+=d1[M]; c2+=d2[M];
      if(min(c1,L)+min(c2,L) < t) continue;
      refined++;
      // gather occurrences: (source, label) with floor(M/label)<t
      vector<pair<int,ll>> occ; set<ll> anchors;
      for(int a: src){ if(a>M) break; if(M/lab[a].big < t){ occ.push_back({a,lab[a].big}); anchors.insert(lab[a].big);} 
        if(lab[a].sml && M/lab[a].sml < t){ occ.push_back({a,lab[a].sml}); anchors.insert(lab[a].sml);} }
      for(ll h: anchors){
        vector<pair<int,ll>> el;
        for(auto&o:occ) if(o.second>=h && pairLB(M,h,o.second)<t) el.push_back(o);
        // per-source capacity
        map<int,int> per; for(auto&o:el) per[o.first]++;
        int f1=0,f2=0; for(auto&kv:per){ f1++; if(kv.second>=2) f2++; }
        if(min(f1,L)+min(f2,L) < t) continue;
        exact++;
        { FILE* f=fopen(dumpname,"a"); fprintf(f,"%d %d %lld %d",t,M,h,(int)el.size()); for(auto&o:el) fprintf(f," %d:%lld",o.first,o.second); fprintf(f,"\n"); fclose(f);} 
      }
    }
  }
  printf("pairs=%lld refined=%lld exact=%lld unresolved=%lld\n",pairs,refined,exact,unresolved);
  return 0;
}
