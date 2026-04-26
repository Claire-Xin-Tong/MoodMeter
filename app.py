"""
MoodMeter - 中英双语情感分析API
基于智谱GLM大模型
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from zhipuai import ZhipuAI
import os
import json
import re
from dotenv import load_dotenv

# 加载.env文件
load_dotenv()

app = FastAPI(title="MoodMeter", description="中英双语情感分析API")

# 挂载静态文件
app.mount("/static", StaticFiles(directory="static"), name="static")


class SentimentRequest(BaseModel):
    text: str


class SentimentResponse(BaseModel):
    sentiment: str  # positive, negative, neutral
    confidence: float  # 0.0 - 1.0
    language: str  # zh or en
    explanation: str


def detect_language(text: str) -> str:
    """简单检测文本语言"""
    # 如果包含中文字符
    if any('\u4e00' <= char <= '\u9fff' for char in text):
        return "zh"
    return "en"


def extract_json(text: str) -> dict:
    """从文本中提取JSON，处理Markdown代码块"""
    # 尝试直接解析
    try:
        return json.loads(text)
    except:
        pass
    
    # 尝试提取Markdown代码块中的JSON
    json_pattern = r'```(?:json)?\s*\n?(.*?)\n?```'
    matches = re.findall(json_pattern, text, re.DOTALL)
    
    if matches:
        try:
            return json.loads(matches[0].strip())
        except:
            pass
    
    # 尝试找到第一个 { 和最后一个 } 之间的内容
    start = text.find('{')
    end = text.rfind('}')
    if start != -1 and end != -1:
        try:
            return json.loads(text[start:end+1])
        except:
            pass
    
    raise ValueError(f"无法从返回内容中提取JSON: {text[:100]}...")


def analyze_sentiment(text: str, api_key: str) -> SentimentResponse:
    """调用智谱GLM API进行情感分析"""
    client = ZhipuAI(api_key=api_key)
    
    language = detect_language(text)
    
    prompt = f"""请分析以下文本的情感倾向，并严格按照JSON格式返回结果，不要包含其他内容：
{{
    "sentiment": "positive/negative/neutral",
    "confidence": 0.0-1.0之间的数值,
    "explanation": "简要解释原因（中文）"
}}

待分析文本：
{text}"""

    response = client.chat.completions.create(
        model="glm-4-flash",  # 使用快速模型
        messages=[{"role": "user", "content": prompt}],
        temperature=0.1,  # 低温度保证稳定输出
    )
    
    content = response.choices[0].message.content
    result = extract_json(content)
    
    return SentimentResponse(
        sentiment=result["sentiment"],
        confidence=result["confidence"],
        language=language,
        explanation=result["explanation"]
    )


@app.get("/", response_class=HTMLResponse)
async def root():
    """返回前端页面"""
    with open("static/index.html", "r", encoding="utf-8") as f:
        return f.read()


@app.post("/api/analyze", response_model=SentimentResponse)
async def analyze(request: SentimentRequest):
    """情感分析API"""
    api_key = os.getenv("ZHIPU_API_KEY")
    if not api_key:
        return SentimentResponse(
            sentiment="error",
            confidence=0.0,
            language="unknown",
            explanation="API key未配置，请设置环境变量 ZHIPU_API_KEY 或创建 .env 文件"
        )
    
    try:
        return analyze_sentiment(request.text, api_key)
    except Exception as e:
        return SentimentResponse(
            sentiment="error",
            confidence=0.0,
            language="unknown",
            explanation=f"分析失败：{str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
