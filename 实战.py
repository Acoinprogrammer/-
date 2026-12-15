# 任务目标：爬取https://movie.douban.com/chart下的豆瓣电影排行榜下所展示的每一部电影信息
# 每一部的电影信息包括标题，电影评分以及电影总评论数
# 异常数据暂不需清理
import requests as req
from lxml import etree

url = 'https://movie.douban.com/chart'

headers = {
'user-agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36'
}

result_html = req.get(url=url,headers = headers).text

movie_title_list = etree.HTML(result_html).xpath('//div[@id="wrapper"]//div[@class="indent"]//table//td[1]//a/@title')
movie_score_list = etree.HTML(result_html).xpath('//div[@id="wrapper"]//div[@class="indent"]//table//td[2]//span[2]/text()')
movie_comment_count_list = etree.HTML(result_html).xpath('//div[@id="wrapper"]//div[@class="indent"]//table//td[2]//span[3]/text()')

print(movie_title_list)
print(movie_score_list)
print(movie_comment_count_list)