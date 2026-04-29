from flask import Flask, request, jsonify
from agents.world_agent import WorldAgent
from agents.player_agent import PlayerAgent
from agents.check_agent import StoryCheckAgent
from agents.push_agent import StoryPushAgent
from agents.llm_agent import LLMAgent

app = Flask(__name__)

# 初始化所有Agent
world_agent = WorldAgent()
player_agent = PlayerAgent()
check_agent = StoryCheckAgent(world_agent)
push_agent = StoryPushAgent()
llm_agent = LLMAgent()

# 加载世界观
world_agent.load_world_config("story_config.json")

@app.route("/api/generate_story", methods=["POST"])
def api_generate_story():
    data = request.get_json()
    player_action = data.get("player_action", "neutral")

    # 玩家画像
    player_profile = player_agent.build_profile(player_action)

    # 国内免费AI生成剧情
    world_info = {
        "game_name": world_agent.game_name,
        "world_rules": world_agent.world_rules,
        "camp_relations": world_agent.camp_relations
    }
    ai_story = llm_agent.generate_ai_story(world_info, player_profile)

    # 合规校验
    is_valid, check_msg = check_agent.check_story(ai_story)
    if not is_valid:
        return jsonify({"code":400, "msg":check_msg, "story":""})

    # 记录推送
    push_agent.push_story(ai_story, player_profile)

    # 返回给Unity/UE
    return jsonify({
        "code": 200,
        "msg": "剧情生成成功",
        "player_profile": player_profile,
        "story_content": ai_story
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)