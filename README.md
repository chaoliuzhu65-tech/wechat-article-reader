# 微信公众号文章读取工具 (WeChat Article Reader)

🤖 **AI 龙虾专用** - 一键读取微信公众号文章内容，无需登录、无需配置 API

---

## 🚀 快速开始

### 方法 1：直接运行 Python 脚本

```bash
# 1. 安装依赖
pip install requests beautifulsoup4

# 2. 读取文章
python3 tools/wechat_article_reader.py <文章 URL>

# 示例
python3 tools/wechat_article_reader.py https://mp.weixin.qq.com/s/1w0wAT773G-hTyJe9fe2VA
```

### 方法 2：在 OpenClaw 中使用 Skill

将 `skills/SKILL.md` 放入你的 OpenClaw skills 目录：

```bash
cp skills/SKILL.md ~/.openclaw/workspace/skills/wechat-article-reader/
```

然后自然语言调用：
```
读一下这篇公众号文章：https://mp.weixin.qq.com/s/xxxxx
```

### 方法 3：AI 龙虾一键部署

```bash
# Clone 本项目
git clone https://github.com/YOUR_USERNAME/wechat-article-reader.git

# 进入目录
cd wechat-article-reader

# 安装依赖
pip install -r requirements.txt

# 读取文章
python3 tools/wechat_article_reader.py <文章 URL>
```

---

## 📋 功能特性

✅ **无需登录** - 直接访问公开文章  
✅ **无需配置** - 没有 API Key、OAuth 等复杂配置  
✅ **提取完整内容** - 标题、公众号、正文、发布时间  
✅ **轻量级** - 仅 100 行代码，易于理解和修改  
✅ **AI 友好** - 输出纯文本，方便 AI 处理  

❌ **不支持** - 付费/会员专享文章  
❌ **不支持** - 需要登录才能访问的文章  
❌ **不提取** - 图片（仅保留图片链接）  

---

## 📁 项目结构

```
wechat-article-reader/
├── README.md              # 本文件
├── requirements.txt       # Python 依赖
├── LICENSE               # MIT 许可证
├── tools/
│   └── wechat_article_reader.py  # 核心工具
├── skills/
│   └── SKILL.md          # OpenClaw Skill 封装
└── examples/
    └── output_sample.md  # 输出示例
```

---

## 🔧 技术原理

### 核心思路

1. **直接访问** mp.weixin.qq.com 文章链接
2. **解析 HTML** 提取关键信息：
   - 标题：`h1#activity-name` 或 `h2.rich_media_title`
   - 公众号：`span.profile_nickname`
   - 正文：`div#js_content` 或 `div.rich_media_content`
3. **输出纯文本** 方便 AI 处理

### 代码核心（约 50 行）

```python
import requests
from bs4 import BeautifulSoup

def fetch_article(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 ...',
        'Accept': 'text/html ...',
    }
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # 提取标题
    title = soup.find('h1', id='activity-name').get_text()
    
    # 提取正文
    content_div = soup.find('div', id='js_content')
    paragraphs = content_div.find_all(['p', 'section'])
    content = '\n'.join([p.get_text() for p in paragraphs])
    
    return {'title': title, 'content': content}
```

---

## 📝 使用示例

### 输入
```
python3 tools/wechat_article_reader.py https://mp.weixin.qq.com/s/1w0wAT773G-hTyJe9fe2VA
```

### 输出
```
============================================================
📰 标题：Walmart 转化率暴跌 66%，AI 智能体商业的方向从一开始就搞错了
📝 公众号：深思 SenseAI
🔗 链接：https://mp.weixin.qq.com/s/1w0wAT773G-hTyJe9fe2VA
============================================================

【正文内容】

Walmart 在 ChatGPT 里嵌入了购物结账功能，结果转化率暴跌了 66%。
OpenAI 随后确认，将逐步淘汰 Instant Checkout 功能...

============================================================
全文共 10614 字
```

---

## ⚠️ 注意事项

1. **请求频率** - 避免短时间内大量请求，可能被微信限流
2. **版权说明** - 读取的内容仅供个人学习研究，请勿用于商业用途
3. **付费文章** - 付费/会员专享文章可能无法完整读取
4. **链接时效** - 部分文章链接可能过期失效

---

## 🤝 贡献指南

欢迎提交 Issue 和 Pull Request！

### 可以改进的方向

- [ ] 支持批量读取（输入多个 URL）
- [ ] 提取阅读量、点赞数、评论数
- [ ] 保存为 Markdown/PDF 格式
- [ ] 支持图片下载
- [ ] 支持视频内容提取
- [ ] 增加代理支持（避免限流）

---

## 📄 许可证

MIT License - 自由使用、修改、分发

---

## 🙏 致谢

本项目借鉴了以下开源项目的思路：

- [weixin-search-mcp](https://pypi.org/project/weixin-search-mcp/) - PyPI 包
- [Access_wechat_article](https://github.com/yeximm/Access_wechat_article) - GitHub 爬虫项目

---

## 📬 联系方式

- GitHub Issues: [提交问题](https://github.com/YOUR_USERNAME/wechat-article-reader/issues)
- 项目主页：[GitHub Repository](https://github.com/YOUR_USERNAME/wechat-article-reader)

---

**最后更新**: 2026-04-06  
**版本**: 1.0.0  
**维护者**: AI 龙虾社区
