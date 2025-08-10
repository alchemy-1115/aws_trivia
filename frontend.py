# 必要なライブラリをインポート
import os
import json
import boto3
import streamlit as st
from enum import Enum
from dotenv import load_dotenv

class Level(Enum):
    """AWS技術レベルを表す列挙型"""
    def __str__(self):
        return f"Level {self.value}"
    
    LEVEL100 = "100"
    LEVEL200 = "200"
    LEVEL300 = "300"
    LEVEL400 = "400"

# .envファイルから環境変数をロード
load_dotenv(override=True)

# タイトルを描画
st.title("AWSの泉～素晴らしきAWS知識～")

level = st.radio("知識レベルを選択してください", Level, horizontal=True)

# チャットボックスを描画
if prompt := st.chat_input("知りたいAWSサービスを入力してね！"):

    # ユーザーのプロンプトを表示
    with st.chat_message("user"):
        # Levelをpromptに適切に反映
        formatted_prompt = f"{str(level)} の {prompt}"
        st.markdown(formatted_prompt)

    # エージェントの回答を表示
    with st.chat_message("assistant"):

        # AgentCoreランタイムを呼び出し
        with st.spinner("考え中…"):
            agentcore = boto3.client('bedrock-agentcore')
            response = agentcore.invoke_agent_runtime(
                agentRuntimeArn=os.getenv("AGENT_RUNTIME_ARN"),
                payload=json.dumps({"prompt": formatted_prompt})
            )

        # 結果のテキストを取り出して表示
        response_body = response["response"].read()
        response_data = json.loads(response_body.decode('utf-8'))
        st.write(response_data["result"]["content"][0]["text"])
