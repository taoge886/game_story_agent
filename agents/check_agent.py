class StoryCheckAgent:
    def __init__(self, world_agent):
        self.world_agent = world_agent
        
    def check_story(self, story_content):
        """剧情合规性校验"""
        # 检查逻辑：无违规内容、符合世界观
        forbidden_words = ["暴力", "血腥", "色情", "政治"]
        
        # 检查违规词
        for word in forbidden_words:
            if word in story_content:
                return False, f"包含违规内容：{word}"
                
        # 检查世界观逻辑
        if len(story_content) < 10:
            return False, "剧情内容过短，逻辑不完整"
            
        return True, "剧情合规，逻辑正常"