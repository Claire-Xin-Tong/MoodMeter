"""
测试智谱GLM API调用
"""
from zhipuai import ZhipuAI

API_KEY = "fa0faced0d874f9786919f38ea0afea5.3pDH3OQOMg3aIoOc"

def test_sentiment_analysis():
    client = ZhipuAI(api_key=API_KEY)
    
    test_text = "今天天气真好，心情很愉快！"
    
    prompt = f"""请分析以下文本的情感倾向，并严格按照JSON格式返回结果：
{{
    "sentiment": "positive/negative/neutral",
    "confidence": 0.0-1.0之间的数值,
    "explanation": "简要解释原因（中文）"
}}

待分析文本：
{test_text}"""

    try:
        response = client.chat.completions.create(
            model="glm-4-flash",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,
        )
        
        print("✅ API调用成功！")
        print(f"\n测试文本: {test_text}")
        print(f"\n模型返回:\n{response.choices[0].message.content}")
        return True
        
    except Exception as e:
        print(f"❌ API调用失败: {e}")
        return False

if __name__ == "__main__":
    test_sentiment_analysis()
