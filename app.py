# 必要なライブラリをインポート
import os, asyncio
from strands import Agent, tool
from strands.tools.mcp import MCPClient
from mcp import stdio_client, StdioServerParameters
from mcp.client.streamable_http import streamablehttp_client
from bedrock_agentcore.runtime import BedrockAgentCoreApp


# MCPクライアント(AWS Knowledge MCP Server)を作成
knowledge_mcp = MCPClient(lambda: streamablehttp_client("https://knowledge-mcp.global.api.aws"))
# MCP(AWS Document MCP Server)を作成
document_mcp = MCPClient(lambda: stdio_client(StdioServerParameters(
    command="uvx",
    args=["awslabs.aws-documentation-mcp-server@latest"]
)))

with knowledge_mcp, document_mcp:
    tools = knowledge_mcp.list_tools_sync() + document_mcp.list_tools_sync()
    # Strandsでエージェントを作成
    agent = Agent("us.anthropic.claude-3-7-sonnet-20250219-v1:0", tools=tools, system_prompt="""
    あなたは優秀なAWSエンジニアです。質問者が入力したAWSサービスとAWS技術レベルに応じて、knowledge_mcpやdocument_mcpのツールを使いつつ実務で使える雑学を1つ披露してください。
    AWS技術レベルは以下のとおりです。
    Level 100 : AWS サービスの概要を解説するレベル
    Level 200 : トピックの入門知識を持っていることを前提に、ベストプラクティス、サービス機能を解説するレベル
    Level 300 : 対象のトピックの詳細を解説するレベル
    Level 400 : 複数のサービス、アーキテクチャによる実装でテクノロジーがどのように機能するかを解説するレベル
    """
    )

    app = BedrockAgentCoreApp()

    @app.entrypoint
    def invoke_agent(payload, context):
        # リクエストのペイロード（中身）からプロンプトを取得
        prompt = payload.get("prompt")

        # エージェントを呼び出してレスポンスを返却
        return {"result": agent(prompt).message}

    app.run()
    