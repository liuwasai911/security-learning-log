from logstat import count_ips, top5
assert count_ips([]) == {}
assert count_ips(["1.1.1.1"]) == {"1.1.1.1": 1}
d = count_ips(["1.1.1.1", "2.2.2.2", "1.1.1.1","3.3.3.3"])
assert top5(d) == [("1.1.1.1", 2), ("2.2.2.2", 1), ("3.3.3.3", 1)]
print("测试通过")