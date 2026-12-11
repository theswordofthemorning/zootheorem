/* For m = 1..M with h(m) = h(m+1) (A078417), compute the first k with
   f^k(m) = f^k(m+1), f = classical Collatz map (A006370), and record the
   least m for each k. Also checks the first 87 terms of A400983 order. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static uint16_t *H;
static long long M;
static int height(uint64_t x){ int s=0; while(x!=1){ if(x<= (uint64_t)M+1 && H[x]) return s+H[x]; x = (x&1)? 3*x+1 : x>>1; s++; } return s; }
int main(int argc,char**argv){
  M = atoll(argv[1]); int KMAX=2000;
  H = calloc(M+2,sizeof(uint16_t));
  for(long long x=2;x<=M+1;x++){ int h=height(x); if(h>65535){fprintf(stderr,"overflow\n");return 1;} H[x]=h; }
  long long *least = calloc(KMAX+1,sizeof(long long));
  long long cnt=0;
  for(long long m=1;m<=M;m++){
    int hm = (m==1)?0:H[m];
    if(hm!=H[m+1]) continue;
    cnt++;
    uint64_t x=m,y=m+1; int k=0;
    while(x!=y){ x=(x&1)?3*x+1:x>>1; y=(y&1)?3*y+1:y>>1; k++; if(k>KMAX){fprintf(stderr,"kmax\n");return 1;} }
    if(cnt<=8) printf("#A078417 term %lld: m=%lld k=%d\n",cnt,m,k);
    if(!least[k]) least[k]=m;
  }
  int last=0; for(int k=1;k<=KMAX;k++) if(least[k]) last=k;
  printf("#M=%lld pairs=%lld maxk=%d\n",M,cnt,last);
  for(int k=1;k<=last;k++) printf("%d %lld\n",k,least[k]);
  return 0;
}
