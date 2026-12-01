/* One-side DP: B[n][k] = orderings of 0..n-1 starting at 0, cut into k nonempty visits,
   no visit containing a monotone run of 3 consecutive labels. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){int n=atoi(argv[1]); size_t M=(size_t)1<<n; int K=n+1; size_t S=(size_t)n*3*K;
 uint64_t*dp=calloc(M*S,8); if(!dp){puts("oom");return 1;}
 #define I(mask,l,d,k) ((mask)*S+((size_t)(l)*3+(d))*K+(k))
 dp[I((size_t)1,0,0,1)]=1;
 for(size_t mask=1;mask<M;mask+=2)for(int l=0;l<n;l++){if(!(mask>>l&1))continue;
  for(int d=0;d<3;d++)for(int k=1;k<=n;k++){uint64_t c=dp[I(mask,l,d,k)];if(!c)continue;
   for(int v=1;v<n;v++){if(mask>>v&1)continue; size_t nm=mask|((size_t)1<<v);
     int nd=(v==l+1)?1:(v==l-1)?2:0;
     if(!(nd&&nd==d)) dp[I(nm,v,nd,k)]+=c;   /* continue same visit */
     if(k<n) dp[I(nm,v,0,k+1)]+=c; }}}      /* cut: new visit */
 printf("%d",n); for(int k=1;k<=n;k++){uint64_t s=0;for(int l=0;l<n;l++)for(int d=0;d<3;d++)s+=dp[I(M-1,l,d,k)];printf(" %llu",(unsigned long long)s);} puts(""); return 0;}
