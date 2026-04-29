class PlayerAgent:
    def build_profile(self, player_action):
        """构建玩家行为画像"""
        profile = {
            "action": player_action,
            "personality": "",
            "camp_tendency": "",
            "description": ""
        }
        
        if player_action == "help_villain":
            profile["personality"] = "叛逆、冒险、不拘规则"
            profile["camp_tendency"] = "偏向反派阵营"
            profile["description"] = "玩家选择帮助反派，具有叛逆性格"
            
        elif player_action == "refuse_villain":
            profile["personality"] = "正义、守序、坚定"
            profile["camp_tendency"] = "偏向正派阵营"
            profile["description"] = "玩家拒绝反派，坚守正义立场"
            
        else:
            profile["personality"] = "中立、谨慎、理性"
            profile["camp_tendency"] = "中立阵营"
            profile["description"] = "玩家保持中立，谨慎观察局势"
            
        return profile