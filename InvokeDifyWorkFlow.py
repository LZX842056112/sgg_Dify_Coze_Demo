import requests
import json
import os
import dotenv

dotenv.load_dotenv()

url = "https://api.dify.ai/v1/workflows/run"

headers = {
    'Authorization': os.getenv("DIFY_API_KEY"),
    'Content-Type': 'application/json'
}

data = {
    "inputs": {"feedback": "商品的外包装坏了"},
    "response_mode": "streaming",
    "user": "shk456"
}

try:
    # 发送POST请求，json参数会自动将字典序列化为JSON并设置Content-Type
    response = requests.post(url, headers=headers, json=data)

    # 检查请求是否成功 (状态码为200)
    response.raise_for_status()

    # 由于响应模式是流式（streaming），可能需要迭代处理响应内容
    # 如果API返回的是JSON流，此处需要根据具体协议进行解析
    print("Status Code:", response.status_code)
    print("Response Content:")
    print(response.text)  # 或者使用 response.json() 如果返回的是标准JSON

except requests.exceptions.HTTPError as err:
    print(f"HTTP error occurred: {err}")
except Exception as err:
    print(f"Other error occurred: {err}")
