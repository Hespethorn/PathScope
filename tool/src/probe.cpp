#include <cstdio>
#include <cstdint>
#include <cstdlib>
#include <ctime>
#include <cerrno>
#include <unistd.h>
#include <sched.h>
#include <sys/syscall.h>
#include <sys/ioctl.h>
#include <linux/perf_event.h>
static volatile uint64_t sink;
static uint64_t table[32768];
static uint64_t ns(clockid_t c){timespec t{};if(clock_gettime(c,&t))abort();return uint64_t(t.tv_sec)*1000000000+t.tv_nsec;}
static int pmu(uint64_t config){if(std::getenv("PATHSCOPE_DISABLE_PMU")){errno=ENOTSUP;return -1;}perf_event_attr a{};a.type=PERF_TYPE_HARDWARE;a.size=sizeof(a);a.config=config;a.disabled=1;a.exclude_kernel=1;a.exclude_hv=1;a.read_format=PERF_FORMAT_TOTAL_TIME_ENABLED|PERF_FORMAT_TOTAL_TIME_RUNNING;return syscall(SYS_perf_event_open,&a,0,-1,-1,0);}
struct Count{uint64_t count,enabled,running;};
__attribute__((noinline)) static uint64_t kernel(char k){uint64_t v=0x9e3779b97f4a7c15ull; uint64_t n=k=='S'?12000000:k=='O'?4000000:18000000; if(k=='C'){for(uint64_t i=0;i<n;i++){v=v*6364136223846793005ull+1442695040888963407ull;asm volatile("":"+r"(v));}}else if(k=='O'){for(uint64_t i=0;i<n;i++){v=table[v&32767]^(v>>15);asm volatile("":"+r"(v));}}else{for(uint64_t i=0;i<n;i++){v^=v<<13;v^=v>>7;v^=v<<17;asm volatile("":"+r"(v));}} sink=v;return v;}
int main(int argc,char**argv){if(argc!=2)return 2;for(uint64_t i=0;i<32768;i++)table[i]=i*11400714819323198485ull+0x517cc1b727220a95ull; int cy=pmu(PERF_COUNT_HW_CPU_CYCLES),ec=cy<0?errno:0;int in=pmu(PERF_COUNT_HW_INSTRUCTIONS),ei=in<0?errno:0;for(char*k=argv[1];*k;k++){int c0=sched_getcpu();Count cc{},ic{};if(cy>=0){if(ioctl(cy,PERF_EVENT_IOC_RESET,0)||ioctl(cy,PERF_EVENT_IOC_ENABLE,0))abort();}if(in>=0){if(ioctl(in,PERF_EVENT_IOC_RESET,0)||ioctl(in,PERF_EVENT_IOC_ENABLE,0))abort();}auto w0=ns(CLOCK_MONOTONIC_RAW),t0=ns(CLOCK_THREAD_CPUTIME_ID);uint64_t val=kernel(*k);auto t1=ns(CLOCK_THREAD_CPUTIME_ID),w1=ns(CLOCK_MONOTONIC_RAW);if(cy>=0){if(ioctl(cy,PERF_EVENT_IOC_DISABLE,0)||read(cy,&cc,sizeof cc)!=sizeof cc)abort();}if(in>=0){if(ioctl(in,PERF_EVENT_IOC_DISABLE,0)||read(in,&ic,sizeof ic)!=sizeof ic)abort();}printf("{\"kernel\":\"%c\",\"cpu_ns\":%llu,\"wall_ns\":%llu,\"cpu_before\":%d,\"cpu_after\":%d,\"checksum\":\"%016llx\",\"cycles_errno\":%d,\"instructions_errno\":%d,\"cycles\":%llu,\"cycles_enabled\":%llu,\"cycles_running\":%llu,\"instructions\":%llu,\"instructions_enabled\":%llu,\"instructions_running\":%llu}\n",*k,(unsigned long long)(t1-t0),(unsigned long long)(w1-w0),c0,sched_getcpu(),(unsigned long long)val,ec,ei,(unsigned long long)cc.count,(unsigned long long)cc.enabled,(unsigned long long)cc.running,(unsigned long long)ic.count,(unsigned long long)ic.enabled,(unsigned long long)ic.running);fflush(stdout);}if(cy>=0)close(cy);if(in>=0)close(in);}
