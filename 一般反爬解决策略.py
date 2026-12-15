import requests as req
from lxml import etree
import time

url = 'http://movie.douban.com'

# 第一种：headers信息不完善。这个需要自己根据所需要爬取的网站的特点以及自己爬取网站日积月累的经验自行判断
# 一般都是user-agent,cookie,referer这三个属性没补充

# 第二种则是访问网页速度过快，导致触发了反爬机制
# 只需要先导入time包，即import time
# 然后使用time.sleep(X)在指定位置代表执行完此代码之气俺的代码之后暂停X秒后继续执行代码
time.sleep(3)

# 其他的需要自行探索，这里只讲解最基础的