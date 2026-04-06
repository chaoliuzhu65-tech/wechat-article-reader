#!/usr/bin/env python3
"""
微信公众号文章读取工具
通过直接访问 mp.weixin.qq.com 读取文章正文内容

使用方法:
    python3 wechat_article_reader.py <文章 URL>
    
示例:
    python3 wechat_article_reader.py https://mp.weixin.qq.com/s/1w0wAT773G-hTyJe9fe2VA
"""

import sys
import requests
from bs4 import BeautifulSoup
import re

def fetch_article(url):
    """获取微信公众号文章内容"""
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        response.encoding = 'utf-8'
        
        html = response.text
        soup = BeautifulSoup(html, 'html.parser')
        
        # 提取标题
        title = ""
        title_tag = soup.find('h1', id='activity-name')
        if title_tag:
            title = title_tag.get_text().strip()
        else:
            title_tag = soup.find('h2', class_='rich_media_title')
            if title_tag:
                title = title_tag.get_text().strip()
        
        # 提取公众号名称
        account_name = ""
        account_tag = soup.find('span', class_='profile_nickname')
        if account_tag:
            account_name = account_tag.get_text().strip()
        
        # 提取正文内容
        content_div = soup.find('div', id='js_content')
        if not content_div:
            content_div = soup.find('div', class_='rich_media_content')
        
        content = ""
        if content_div:
            # 提取所有段落
            paragraphs = content_div.find_all(['p', 'section'])
            for p in paragraphs:
                text = p.get_text().strip()
                if text and len(text) > 1:
                    content += text + "\n\n"
        
        # 提取发布时间
        publish_date = ""
        date_pattern = r'\d{4}年\d{2}月\d{2}日'
        date_match = re.search(date_pattern, html)
        if date_match:
            publish_date = date_match.group()
        
        return {
            'title': title,
            'account': account_name,
            'publish_date': publish_date,
            'content': content.strip(),
            'url': url
        }
        
    except requests.exceptions.RequestException as e:
        return {'error': f'请求失败：{str(e)}'}
    except Exception as e:
        return {'error': f'解析失败：{str(e)}'}

def main():
    if len(sys.argv) < 2:
        print("使用方法：python3 wechat_article_reader.py <文章 URL>")
        print("示例：python3 wechat_article_reader.py https://mp.weixin.qq.com/s/xxxxx")
        sys.exit(1)
    
    url = sys.argv[1]
    print(f"正在读取文章：{url}\n")
    
    result = fetch_article(url)
    
    if 'error' in result:
        print(f"❌ {result['error']}")
        sys.exit(1)
    
    print("=" * 60)
    print(f"📰 标题：{result['title']}")
    print(f"📝 公众号：{result['account']}")
    if result['publish_date']:
        print(f"📅 发布时间：{result['publish_date']}")
    print(f"🔗 链接：{result['url']}")
    print("=" * 60)
    print("\n【正文内容】\n")
    print(result['content'])
    print("\n" + "=" * 60)
    print(f"全文共 {len(result['content'])} 字")

if __name__ == '__main__':
    main()
