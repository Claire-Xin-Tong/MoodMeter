# MoodMeter 🎭

> 中英双语情感分析工具 | Powered by 智谱GLM

一个简洁优雅的情感分析Web应用，支持中英文文本的情感识别与分析。

## ✨ 功能特点

- 🌐 **双语支持** - 自动识别中英文文本
- 🎯 **情感分类** - 正面/负面/中性三分类
- 📊 **置信度评分** - 提供分析结果的可信度
- 💡 **结果解释** - 简要说明情感判断依据
- 🎨 **简洁界面** - 现代化UI设计，一目了然

## 🚀 快速开始

### 1. 获取API Key

访问 [智谱AI开放平台](https://open.bigmodel.cn/) 注册账号，获取API Key。

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置环境变量

```bash
export ZHIPU_API_KEY="your-api-key-here"
```

### 4. 运行服务

```bash
python app.py
```

访问 http://localhost:8000 即可使用。

## 📦 部署到HuggingFace Spaces

1. Fork本仓库到你的HuggingFace账号
2. 在Settings中添加Secret: `ZHIPU_API_KEY`
3. 选择SDK为Docker或Python
4. 自动部署完成！

## 🛠️ API接口

### POST `/api/analyze`

**请求体:**
```json
{
  "text": "今天天气真好，心情很愉快！"
}
```

**响应:**
```json
{
  "sentiment": "positive",
  "confidence": 0.95,
  "language": "zh",
  "explanation": "文本中包含积极词汇'真好'、'愉快'，表达正面情绪。"
}
```

## 📝 技术栈

- **后端**: FastAPI + 智谱GLM API
- **前端**: 原生HTML/CSS/JavaScript
- **模型**: GLM-4-Flash（快速响应）

## 📄 License

MIT License

## 👤 Author

- GitHub: [Claire-Xin-Tong](https://github.com/Claire-Xin-Tong)
- 项目背景: 复旦本科→曼大计算语言学硕士，NLP方向求职中 🎓

---

如果这个项目对你有帮助，欢迎 ⭐ Star！
