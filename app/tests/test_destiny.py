import unittest
from app.fortel.destiny.config.config import Config
from app.fortel.model.destiny import Destiny
from app.fortel.model.data import Data
from app.fortel.calendar.util.lunar import Lunar
from app.fortel.util.json_util import JsonUtil

class TestDestiny(unittest.TestCase):
    
    def test_create_destiny(self):
        """测试创建命盘"""
        # 创建配置
        config = Config(
            config_type=Config.ConfigType.SKY,
            sex=Data.Sex.F,
            born_year=1944,
            born_month=5,
            born_day=11,
            is_double_month=False,
            born_time_ground=Data.GroundTime.getByName("寅")
        )
        
        # 创建命盘
        destiny = Destiny(config)
        
        # 验证命盘创建成功
        self.assertIsNotNone(destiny)
        
        # 测试JSON序列化
        json_str = JsonUtil.to_json(destiny)
        self.assertIsInstance(json_str, str)
        self.assertGreater(len(json_str), 0)
        
        print("命盘JSON字符串:")
        print(json_str)
        
    def test_create_destiny_female(self):
        """测试创建女性命盘"""
        # 创建配置
        config = Config(
            config_type=Config.ConfigType.SKY,
            sex=Data.Sex.F,
            born_year=1944,
            born_month=5,
            born_day=11,
            is_double_month=False,
            born_time_ground=Data.GroundTime.getByName("寅")
        )
        
        # 创建命盘
        destiny = Destiny(config)
        
        # 验证命盘创建成功
        self.assertIsNotNone(destiny)
        
        # 测试JSON序列化
        json_str = JsonUtil.to_json(destiny)
        self.assertIsInstance(json_str, str)
        self.assertGreater(len(json_str), 0)
        
        print("女性命盘JSON字符串:")
        print(json_str)
        
        # 将结果保存到本地文件
        import os
        output_dir = "test_results"
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, "female_destiny.json")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(json_str)
        print(f"女性命盘JSON字符串已保存到: {output_file}")

if __name__ == '__main__':
    unittest.main()
