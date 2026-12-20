import sys
def count_ips(ips):
    d = {}
    for ip in ips:
        d[ip] = d.get(ip, 0) + 1
    return d
def top5(d):
    return sorted(d.items(),key = lambda x: x[1],reverse = True)[:5]
if main := __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法:python3 logstat.py <日志文件路径>")
        sys.exit()
    path = sys.argv[1]
    ips = []
    with open(path,"r") as f:
        for line in f:
            ips.append(line.split()[0])
    top = top5(count_ips(ips))
    for ip,count in top:
        print(f"{ip}出现次数为{count}")
