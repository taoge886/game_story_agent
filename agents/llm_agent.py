import requests
import json

class LLMAgent:
    def __init__(self, ai_config_path="ai_config.json"):
        with open(ai_config_path, "r", encoding="utf-8") as f:
            self.cfg = json.load(f)
            
        self.api_url = self.cfg["model_api_url"]
        self.api_key = self.cfg["api_key"]
        self.model = self.cfg["model_name"]
        self.temperature = self.cfg["temperature"]

    def generate_ai_story(self, world_info, player_profile):
        """国内免费大模型生成游戏剧情（无需翻墙、免费直连）"""
        prompt = f"""
你是专业奇幻RPG游戏剧情AI，严格遵守世界观：
{json.dumps(world_info, ensure_ascii=False, indent=2)}

玩家行为画像：
{json.dumps(player_profile, ensure_ascii=False, indent=2)}

请生成一段游戏内剧情分支：
- 带NPC对话
- 带任务提示
- 贴合世界观逻辑
- 简短、适合游戏弹窗展示
- 不要违规内容
- 直接输出剧情，不要多余说明
"""

        data = {
            "model": self.model,
            "temperature": self.temperature,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }

        try:
            res = requests.post(
                url=self.api_url,
                json=data,
                timeout=30
            )
            res_json = res.json()
            return res_json["choices"][0]["message"]["content"].strip()
        except Exception as e:
            return f"AI剧情生成失败：{str(e)}"