#include <stdio.h>

int main() {
    int t, n, k;
    long long x;
    scanf("%d", &t);
   while (t--){scanf("%d %d %lld",&n,&k,&x);
        int a[n],count=0,sum=0;
    for (int i=0; i<n; i++){scanf("%d", &a[i]);sum=sum+a[i]; }
    for (int l = 1; l <= n * k; l++) {if (sum>=x){count = count + 1; }}
   printf("%d\n", count);}return 0;
}