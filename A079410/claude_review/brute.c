/* Literal transcription of the FORTRAN rule: labels 1..2n, path fixes 1 and 2n,
   interior eyelets need an opposite-side neighbour, crossing iff 0<Q<1 exactly
   where Q=NUM/NEN as in lacros.txt. DFS with incremental checks. */
#include <stdio.h>
#include <stdlib.h>
static int n,N2,p[40],used[40]; static long long cnt,fixedc;
static int side(int e){return e<=n;}
static int crosses(int a,int b,int c,int d){ /* segments a-b, c-d, both cross-side */
  int II,JJ,KK,LL;
  if(side(a)){II=a;JJ=N2+1-b;}else{II=b;JJ=N2+1-a;}
  if(side(c)){KK=c;LL=N2+1-d;}else{KK=d;LL=N2+1-c;}
  long NUM=II-KK, NEN=LL-JJ+NUM; if(NEN==0) return 0;
  if(NEN<0){NUM=-NUM;NEN=-NEN;}
  return NUM>0 && NUM<NEN; /* 0<Q<1 exactly */
}
static void dfs(int k){ /* p[0..k-1] placed */
  if(k==N2){ cnt++; int f=1; for(int t=0;t<N2;t++) if(p[t]+p[N2-1-t]!=N2+1){f=0;break;} fixedc+=f; return; }
  for(int e=2;e<=N2;e++){ if(used[e]) continue; if(e==N2 && k!=N2-1) continue; if(k==N2-1 && e!=N2) continue;
    p[k]=e;
    /* interior eyelet p[k-1] (k-1>=1) now has both neighbours */
    if(k-1>=1 && side(p[k-2])==side(p[k-1]) && side(p[k])==side(p[k-1])) continue;
    if(side(p[k-1])!=side(e)){ int bad=0;
      for(int t=1;t<k;t++) if(side(p[t-1])!=side(p[t]) && crosses(p[t-1],p[t],p[k-1],e)){bad=1;break;}
      if(bad) continue; }
    used[e]=1; dfs(k+1); used[e]=0; }
}
int main(int c,char**v){ for(n=atoi(v[1]);n<=atoi(v[2]);n++){ N2=2*n; cnt=fixedc=0; for(int i=0;i<40;i++)used[i]=0;
  p[0]=1; used[1]=1; dfs(1); printf("%d %lld %lld %lld\n",n,(cnt+fixedc)/2,cnt,fixedc); fflush(stdout);} }
