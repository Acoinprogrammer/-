# 导包
import requests as req
# 攥写你要爬取的网页的网址
# 以豆瓣为例子
url = 'https://www.douban.com/'
# 通过req.get(url=your_url)来进行一次爬取，返回的是一个服务器对HTPP请求的所有响应信息
url_result = req.get(url=url)
# 打印结果为其访问状态的code
print(url_result)
# 常见的打印结果有以下几种:
# <Response [200]>代表访问成功
# <Response [404]>代表页面不存在
# <Response [403]>代表访问被拦截,禁止访问
# <Response [500]>代表服务器内部存在错误
# <Response [301]>或者<Response [302]>代表当前访问被重定向,即会访问为其他的网页

