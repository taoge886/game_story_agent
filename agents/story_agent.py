class StoryAgent:
    def __init__(self, world_agent):
        self.world_agent = world_agent
        
    def generate_story(self, player_profile):
        """根据玩家画像生成个性化剧情分支"""
        action = player_profile["action"]
        
        if action == "help_villain":
            return """
你选择帮助反派NPC逃离守卫的追捕，反派告诉你他被诬陷的真相。
正派阵营对你产生敌意，你解锁隐藏任务【深渊的真相】，
所有反派NPC对你的好感度大幅提升。
"""
            
        elif action == "refuse_villain":
            return """
你坚定拒绝反派的请求，守卫将反派成功逮捕。
正派阵营对你表示赞赏，你获得【正义勋章】，
解锁主线任务【守护城邦安宁】。
"""
            
        else:
            return """
你保持中立，默默看着反派与守卫对峙。
双方都不会敌视你，你可以自由选择后续阵营，
解锁中立专属任务【旁观者的抉择】。
"""