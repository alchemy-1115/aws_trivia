# 必要なライブラリをインポート
import requests

# ローカルサーバーにリクエストを実施
response = requests.post(
    url="http://localhost:8080/invocations",
    headers={"Content-Type": "application/json"},
    json={"prompt": "Level 100のBedrockについて教えて"}
)

# レスポンスを画面に表示
print(response.json())
