import requests as req
# url和headers
# req.get(url=...,headers=...)
# 其中url是你要访问的网页的网址，headers是随请求或响应发送的键值对元数据,用于传递内容类型 认证 缓存 客户端信息等附加控制信息
# 现如今,只带url不带headers的话想爬取一个网站几乎不可能。headers是几乎必带的
# 因为headers就相当于一个通行证.你的通行证不完善一般情况下几乎不会放行,即允许网页的访问
# 所以需要补全headers.每一个网站都有不同的headers
# 补全headers头的话,需要手动打开浏览器访问你需要爬取的网页,按F12或者
# 点击浏览器设置中的开发者工具,再点击NetWork(网络工具)
# 再找到对应的访问包.点击Headers.往下滑动找到Requests headers
# 里面就有每一条属性名以及对应的名字
# 可以一条一条尝试.不过一般情况下只需要传headers的时候
# headers中包含这几个属性就行了：
# user-agent，cookie，referer
# 样例代码如下所示:
url = 'https://www.douban.com/'
T1_result = req.get(url=url)
# 返回418代表请求被拦截
print(T1_result)
headers = {
    'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36'
}
T2_result = req.get(url=url,headers=headers)
print(T2_result)

# 需要返回的网页代码可以通过req.get(...).text来获得
T2_result = req.get(url=url,headers=headers).text
print(T2_result)
