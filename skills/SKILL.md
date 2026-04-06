---
name: wechat-article-reader
description: 读取微信公众号文章内容。输入文章 URL，返回标题、公众号、正文内容。
argument-hint: "<文章 URL>"
version: "1.0.0"
user-invocable: true
allowed-tools: Bash
---

# 微信公众号文章读取 Skill

## 功能说明

直接访问 mp.weixin.qq.com 读取微信公众号文章的正文内容，无需登录、无需配置。

**支持：**
- 提取文章标题
- 提取公众号名称
- 提取完整正文内容
- 提取发布时间（如有）

**限制：**
- 仅支持公开可访问的文章
- 需要网络连接
- 部分付费/会员专享文章可能无法读取

---

## 使用方法

### 自然语言触发

用户说：
- "读一下这篇公众号文章：[URL]"
- "帮我看看这个微信文章讲了什么"
- "提取这篇文章的内容"

### 命令触发

```
/wechat-read <文章 URL>
```

---

## 执行流程

1. 接收用户提供的微信公众号文章 URL
2. 调用 `python3 tools/wechat_article_reader.py <URL>`
3. 解析返回的标题、公众号、正文内容
4. 整理输出给用户

---

## 输出格式

```
📰 标题：{文章标题}
📝 公众号：{公众号名称}
📅 发布时间：{发布时间}
🔗 链接：{文章 URL}

【正文内容】

{完整正文}

全文共 {字数} 字
```

---

## 工具位置

```
/root/.openclaw/workspace/tools/wechat_article_reader.py
```

---

## 依赖

- Python 3.11+
- requests
- beautifulsoup4

安装依赖：
```bash
pip install requests beautifulsoup4
```

---

## 注意事项

1. **请求频率**：避免短时间内大量请求，可能被微信限流
2. **版权说明**：读取的内容仅供个人学习研究，请勿用于商业用途
3. **付费文章**：付费/会员专享文章可能无法完整读取
4. **图片处理**：当前版本仅提取文字，图片会以链接形式保留

---

## 示例

**输入：**
```
读一下这篇文章：https://mp.weixin.qq.com/s/1w0wAT773G-hTyJe9fe2VA
```

**输出：**
```
📰 标题：Walmart 转化率暴跌 66%，AI 智能体商业的方向从一开始就搞错了
📝 公众号：深思 SenseAI
🔗 链接：https://mp.weixin.qq.com/s/1w0wAT773G-hTyJe9fe2VA

【正文内容】

Walmart 在 ChatGPT 里嵌入了购物结账功能，结果转化率暴跌了 66%。
OpenAI 随后确认，将逐步淘汰 Instant Checkout 功能...

全文共 10614 字
```

---

**最后更新**: 2026-04-06  
**维护者**: 数字分身项目组
