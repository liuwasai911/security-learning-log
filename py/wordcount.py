def count_words(text):
    """把文本拆成词，用字典数每个词出现几次"""
    d = {}
    for w in text.split():          # split() 默认按空格拆词
        d[w] = d.get(w, 0) + 1      # D2 的老套路：没见过当0，见到就+1
    return d

def top3(d):
    """按出现次数从多到少排序，取前3名"""
    return sorted(d.items(), key=lambda x: x[1], reverse=True)[:3]

if __name__ == '__main__':          # D5 守卫：直接跑才执行
    text = 'apple banana apple pear banana apple'
    result = count_words(text)
    print(result)                   # 看看完整统计
    print(top3(result))             # 输出 Top 3