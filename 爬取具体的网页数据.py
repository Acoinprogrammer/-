import requests as req
from lxml import etree

# 既然网页请求正常且能正常获得
# 那么我们如何获取具体的数据，比如这一块
# 我们就需要用到来自lxml包下的etree工具了
# 具体模板为etree.HTML(your_html).xpath('...')
# your_html代表通过req.get(...).text得到的HTML页面,xpath里代表你需要获取的数据所处的位置，用于获取所处位置的数据
# 讲解xpath的使用之前，需要先讲解一些前置知识：
# 通过requests.get获取的网页中的每个标签我们称呼为节点
# 每个节点都有其上下级关系
# 比如
# <div class='a1'>
#     <div class='a2'>
#          <div class='a3'>
#          </div>
#     </div>
# </div>
# class为a2的父节点为class=a1的div,其子节点为class='a3'的子节点
# 之后我们就是这样定位爬取目标数据的位置从而进行数据爬取
# xpath的返回值为列表，返回的列表中所有属性默认为str。常用的属性如下：
# A//B 代表A下所有的B。写在开头的//A代表当前爬取页面下的所有A
# <div>
#     <div></div>
# </div>
# xpath('//div')
# 返回 [第一个div对象,第二个div对象]
# A/B 代表A下的第一个子挂载节点B，比如
# <div>
# <li></li>
# <li></li>
# </div>
# xpath('//div/li')
# 返回 [第一个li对象]
# A/@X 代表获取A节点的X属性
# <div @class='a1'>
# </div>
# xpath('//div/@class')
# 返回 ['a1']
# A/@text() 代表返回A下的所有文本内容
# <div>
#     <h3>你好，爬虫</h3>
# </div>
# xpath('//h3/text()')
# 返回 ['你好，爬虫']

# 样例代码如下:
url = 'https://movie.douban.com/'

headers = {
'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36',        # 你已有的
'Referer': 'https://movie.douban.com/',
'cookie':'ll="108305"; bid=Is04tJNqd5k; __utmz=30149280.1796646471.1.1.utmcsr=(direct)|utmccn=(direct)|utmcmd=(none); _pk_id.100001.4cf6=c4a479bb35c25c61.1796647627.; _vwo_uuid_v2=D694E8FDF5372D794A1C247CBA580A0E5|d4c1b9c17fd3f89c7056b0220bace516; __utma=30149280.612266789.1796646471.1796738069.1796792692.4; __utmc=30149280; __utmb=30149280.1.10.1796792692; __utma=223695111.810683085.1796647627.1796650533.1796792698.3; __utmb=223695111.0.10.1796792698; __utmc=223695111; __utmz=223695111.1796792698.3.2.utmcsr=douban.com|utmccn=(referral)|utmcmd=referral|utmcct=/; _pk_ref.100001.4cf6=%5B%22%22%2C%22%22%2C1796792698%2C%22https%3A%2F%2Fwww.douban.com%2F%22%5D; _pk_ses.100001.4cf6=1; ap_v=0,6.0'
}

get_result = req.get(url=url,headers=headers)

get_html = get_result.text

movie_title1 = etree.HTML(get_html).xpath('//div[@id="wrapper"]//div[@class="screening-bd"]//ul[@class="ui-slide-content"]//li[@class="ui-slide-item s"]//li[@class="title"]//a/text()')
movie_title2 = etree.HTML(get_html).xpath('//div[@id="wrapper"]//div[@class="screening-bd"]//ul[@class="ui-slide-content"]//li[@class="ui-slide-item"]//li[@class="title"]//a/text()')

print(movie_title1+movie_title2)
