import json

class WorldAgent:
    def __init__(self):
        self.game_name = ""
        self.world_rules = {}
        self.characters = []
        self.camp_relations = {}
        
    def load_world_config(self, config_path):
        """加载游戏世界观配置"""
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)
        
        self.game_name = config.get("game_name", "未知游戏")
        self.world_rules = config.get("world_rules", {})
        self.characters = config.get("characters", [])
        self.camp_relations = config.get("camp_relations", {})