import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# 1. 配置代理（使用你的日本节点）
proxies = {
    'http': 'http://127.0.0.1:7890',
    'https': 'http://127.0.0.1:7890'
}

# 2. 从真实 Chrome 浏览器复制的完整请求头 (这是关键！)
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8',
    'Accept-Language': 'zh-CN,zh;q=0.9,ja;q=0.8,en;q=0.7',
    'Accept-Encoding': 'gzip, deflate, br',
    'Cache-Control': 'max-age=0',
    'Sec-Ch-Ua': '"Not(A:Brand";v="99", "Google Chrome";v="134", "Chromium";v="134"',
    'Sec-Ch-Ua-Mobile': '?0',
    'Sec-Ch-Ua-Platform': '"Windows"',
    'Sec-Fetch-Dest': 'document',
    'Sec-Fetch-Mode': 'navigate',
    'Sec-Fetch-Site': 'none',
    'Sec-Fetch-User': '?1',
    'Upgrade-Insecure-Requests': '1',
    'Referer': 'https://www.rakuten.co.jp/',
    'Connection': 'keep-alive',
}

# 3. 目标 URL
url = 'https://ranking.rakuten.co.jp/'

print("🔄 正在请求页面（使用完整浏览器请求头）...")
try:
    response = requests.get(url, headers=headers, proxies=proxies, timeout=30)
    response.raise_for_status()
    response.encoding = 'utf-8'
    print(f"✅ 请求成功！状态码：{response.status_code}")
    print(f"📄 页面长度：{len(response.text)} 字符")
except Exception as e:
    print(f"❌ 请求失败：{e}")
    exit()

# 4. 保存一份HTML用于调试 (可选)
with open('rakuten_page.html', 'w', encoding='utf-8') as f:
    f.write(response.text)
print("📁 页面源码已保存至 rakuten_page.html")

# 5. 解析商品信息
soup = BeautifulSoup(response.text, 'html.parser')
items = []

# 查找商品块（乐天排行榜的典型结构）
for block in soup.find_all('div', class_='rankingItem'):
    # 商品名称
    name_tag = block.find('a', class_='item-name')
    name = name_tag.text.strip() if name_tag else "未知商品"
    # 商品价格
    price_tag = block.find('span', class_='price')
    price = price_tag.text.strip() if price_tag else "价格未知"
    # 商品链接
    link_tag = block.find('a')
    link = link_tag['href'] if link_tag else ""

    items.append({
        '商品名称': name,
        '价格': price,
        '链接': link
    })
    print(f"✅ {name} - {price}")

if items:
    df = pd.DataFrame(items)
    df.to_csv('rakuten_ranking.csv', index=False, encoding='utf-8-sig')
    print(f"\n🎉 成功！抓取到 {len(items)} 条商品信息！")
else:
    print("\n⚠️ 未找到商品块。打开 rakuten_page.html 检查结构。")