// Run the integer program with checked register indices and signed arithmetic.
#include <stdio.h>
#include <stdlib.h>
enum { capacity = 1000000, limit = 192 };
static long long values[capacity];
static int verify(const char *path) {
    FILE *file = fopen(path,"r");
    if (!file) return 1;
    int next=1, count[limit]={0}, compared=0;
    long long op,a,b;
    while (fscanf(file,"%lld%lld%lld",&op,&a,&b)==3) {
        if (next>=capacity) return 2;
        if (op==0) { values[next++]=a; continue; }
        if (a<=0 || a>=next || b<=0 || b>=next) return 3;
        if (op==1) values[next++]=values[a]+values[b];
        else if (op==2) values[next++]=values[a]*values[b];
        else if (op<0 && op>-limit) {
            if (values[a]!=values[b]) return 4;
            ++count[-op];
            ++compared;
        } else return 5;
    }
    if (!feof(file) || !compared) return 6;
    fclose(file);
    for (int i=1; i<limit; ++i) if (count[i]) printf("%d %d\n",i,count[i]);
    return 0;
}
int main(int argc,char **argv) { return argc==2 ? verify(argv[1]) : 7; }
