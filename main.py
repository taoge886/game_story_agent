from agents.world_agent import WorldAgent
from agents.player_agent import PlayerAgent
from agents.story_agent import StoryAgent
from agents.check_agent import StoryCheckAgent
from agents.push_agent import StoryPushAgent

def run_game_story_agent():
    print("=" * 60)
    print("🎮 游戏智能剧情生成Agent已启动")
    print("=" * 60)
    
    # 1. 初始化所有Agent
    world_agent = WorldAgent()
    player_agent = PlayerAgent()
    story_agent = StoryAgent(world_agent)
    check_agent = StoryCheckAgent(world_agent)
    push_agent = StoryPushAgent()
    
    # 2. 加载世界观
    world_agent.load_world_config("story_config.json")
    print(f"✅ 已加载游戏世界观：{world_agent.game_name}\n")
    
    # 3. 模拟玩家行为输入
    print("🎯 请选择玩家行为：")
    print("1. 帮助反派NPC")
    print("2. 拒绝反派NPC")
    print("3. 中立观望")
    choice = input("请输入选项(1/2/3)：")
    
    player_action = ""
    if choice == "1":
        player_action = "help_villain"
    elif choice == "2":
        player_action = "refuse_villain"
    else:
        player_action = "neutral"
    
    # 4. 生成玩家画像
    player_profile = player_agent.build_profile(player_action)
    print(f"\n👤 玩家行为画像：{player_profile}\n")
    
    # 5. 生成剧情分支
    story = story_agent.generate_story(player_profile)
    print(f"📖 生成剧情：\n{story}\n")
    
    # 6. 剧情合规校验
    is_valid, msg = check_agent.check_story(story)
    print(f"🔍 合规校验：{msg}\n")
    
    if not is_valid:
        print("❌ 剧情校验不通过，终止推送")
        return
    
    # 7. 推送剧情
    result = push_agent.push_story(story, player_profile)
    print(f"🚀 推送结果：{result}")
    
    print("\n" + "=" * 60)
    print("🎉 智能剧情流程执行完成！")
    print("=" * 60)

if __name__ == "__main__":
    run_game_story_agent()