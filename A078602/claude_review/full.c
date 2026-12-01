/* Direct Hamiltonian-path DP from the OEIS definition (independent of any decomposition).
   Eyelets 0..2n-1 = OEIS 1..2n; left column 0..n-1, right column n..2n-1.
   Path starts at 0, ends at 2n-1. Step code: +1 / -1 if moving to the neighbouring
   label in the same column, else 0. Forbidden: two consecutive equal nonzero codes. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){int n=atoi(argv[1]); int V=2*n; if(n==1){puts("1 1");return 0;}
 int m=V-1; size_t M=(size_t)1<<m; size_t S=(size_t)m*3;
 uint64_t*dp=calloc(M*S,8); if(!dp){puts("oom");return 1;}
 #define IDX(mask,l,d) ((mask)*S+(size_t)(l)*3+(d))
 dp[IDX((size_t)1,0,0)]=1;
 for(size_t mask=1;mask<M;mask+=2) for(int l=0;l<m;l++){ if(!(mask>>l&1))continue;
   for(int d=0;d<3;d++){uint64_t c=dp[IDX(mask,l,d)]; if(!c)continue;
     for(int v=1;v<m;v++){ if(mask>>v&1)continue; int same=((l<n)==(v<n)); int nd=0;
       if(same&&v==l+1)nd=1; else if(same&&v==l-1)nd=2;
       if(nd&&nd==d)continue; dp[IDX(mask|((size_t)1<<v),l,0)+0- (size_t)l*3 + (size_t)v*3 + nd]+=c; }}}
 unsigned __int128 tot=0; size_t full=M-1;
 for(int l=0;l<m;l++)for(int d=0;d<3;d++){uint64_t c=dp[IDX(full,l,d)]; int v=m;
   int same=((l<n)==(v<n)); int nd=0; if(same&&v==l+1)nd=1; else if(same&&v==l-1)nd=2;
   if(nd&&nd==d)continue; tot+=c;}
 printf("%d %llu\n",n,(unsigned long long)tot); return 0;}
