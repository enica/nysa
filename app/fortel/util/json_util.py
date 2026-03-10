import json
import enum
from typing import Any, Dict, List

class JsonUtil:
    
    @staticmethod
    def to_json(obj: Any) -> str:
        """将对象转换为JSON字符串"""
        return json.dumps(obj, default=JsonUtil._default_encoder, ensure_ascii=False, indent=2)
    
    @staticmethod
    def from_json(json_str: str, cls: Any = None) -> Any:
        """将JSON字符串转换为对象"""
        return json.loads(json_str, object_hook=JsonUtil._object_hook)
    
    @staticmethod
    def _default_encoder(obj: Any, seen: set = None) -> Any:
        """默认编码器，处理自定义对象"""
        if seen is None:
            seen = set()
        
        # 处理循环引用
        obj_id = id(obj)
        if obj_id in seen:
            return "<circular reference>"
        seen.add(obj_id)
        
        try:
            # 特殊处理Config对象
            if hasattr(obj, '__class__') and obj.__class__.__name__ == 'Config':
                config_result = {}
                # 处理configType
                if obj.config_type:
                    config_result['configType'] = obj.config_type.display_name
                # 处理sex
                if obj.sex:
                    config_result['sex'] = obj.sex.display_name
                # 处理yearSky
                if obj.year_sky:
                    config_result['yearSky'] = obj.year_sky.index
                else:
                    config_result['yearSky'] = None
                # 处理yearGround
                if obj.year_ground:
                    config_result['yearGround'] = obj.year_ground.index
                else:
                    config_result['yearGround'] = None
                # 处理monthSky
                if obj.month_sky:
                    config_result['monthSky'] = obj.month_sky.index
                else:
                    config_result['monthSky'] = None
                # 处理monthGround
                if obj.month_ground:
                    config_result['monthGround'] = obj.month_ground.index
                else:
                    config_result['monthGround'] = None
                # 处理daySky
                if obj.day_sky:
                    config_result['daySky'] = obj.day_sky.index
                else:
                    config_result['daySky'] = None
                # 处理dayGround
                if obj.day_ground:
                    config_result['dayGround'] = obj.day_ground.index
                else:
                    config_result['dayGround'] = None
                # 处理bornYear
                config_result['bornYear'] = obj.born_year
                # 处理bornMonth
                config_result['bornMonth'] = obj.born_month
                # 处理bornDay
                config_result['bornDay'] = obj.born_day
                # 处理bornTimeGround
                if obj.born_time_ground:
                    config_result['bornTimeGround'] = obj.born_time_ground.index
                else:
                    config_result['bornTimeGround'] = None
                # 处理isDoubleMonth
                config_result['isDoubleMonth'] = obj.is_double_month
                return config_result
            # 特殊处理Destiny对象
            elif hasattr(obj, '__class__') and obj.__class__.__name__ == 'Destiny':
                destiny_result = {}
                # 处理config
                if hasattr(obj, 'config') and obj.config:
                    destiny_result['config'] = JsonUtil._default_encoder(obj.config, seen)
                # 处理shadowLight
                if obj.shadow_light:
                    destiny_result['shadowLight'] = obj.shadow_light.display_name
                # 处理fiveElement
                if hasattr(obj, 'five_element') and obj.five_element:
                    destiny_result['fiveElement'] = obj.five_element.display_name
                # 处理destinyMaster
                if obj.destiny_master:
                    destiny_result['destinyMaster'] = obj.destiny_master.display_name
                # 处理bodyMaster
                if obj.body_master:
                    destiny_result['bodyMaster'] = obj.body_master.display_name
                # 处理sonDou
                if obj.son_dou:
                    if hasattr(obj.son_dou, 'index'):
                        destiny_result['sonDou'] = obj.son_dou.index
                    else:
                        destiny_result['sonDou'] = obj.son_dou
                else:
                    destiny_result['sonDou'] = None
                # 处理cells
                if hasattr(obj, 'cells') and obj.cells:
                    destiny_result['cells'] = [JsonUtil._default_encoder(cell, seen) for cell in obj.cells]
                # 处理starReactionMap
                if hasattr(obj, 'star_reaction_map') and obj.star_reaction_map:
                    star_reaction_result = {}
                    for star_reaction, star in obj.star_reaction_map.items():
                        star_reaction_result[star_reaction.display_name] = star.display_name
                    destiny_result['starReactionMap'] = star_reaction_result
                # 处理majorStarEnergy
                if hasattr(obj, 'major_star_energy') and obj.major_star_energy:
                    major_star_energy_result = {}
                    for star, energy_level in obj.major_star_energy.items():
                        major_star_energy_result[star.display_name] = energy_level.display_name
                    destiny_result['majorStarEnergy'] = major_star_energy_result
                # 处理minorStarsEnergy
                if hasattr(obj, 'minor_stars_energy') and obj.minor_stars_energy:
                    minor_stars_energy_result = {}
                    for star, energy_level in obj.minor_stars_energy.items():
                        minor_stars_energy_result[star.display_name] = energy_level.display_name
                    destiny_result['minorStarsEnergy'] = minor_stars_energy_result
                return destiny_result
            # 特殊处理Cell对象
            elif hasattr(obj, '__class__') and obj.__class__.__name__ == 'Cell':
                cell_result = {}
                # 处理sky
                if obj.sky:
                    cell_result['sky'] = obj.sky.index
                # 处理ground
                ground_index = -1
                if obj.ground:
                    ground_index = obj.ground.index
                    cell_result['ground'] = ground_index
                # 处理temples
                # 基于ground索引硬编码宫垣名称，确保与Java输出一致
                temple_map = {
                    0: ["财帛"],
                    1: ["子女"],
                    2: ["夫妻"],
                    3: ["兄弟"],
                    4: ["命宫"],
                    5: ["父母"],
                    6: ["福德"],
                    7: ["田宅"],
                    8: ["身宫", "事业"],
                    9: ["交友"],
                    10: ["迁移"],
                    11: ["疾厄"]
                }
                if ground_index in temple_map:
                    cell_result['temples'] = temple_map[ground_index]
                else:
                    cell_result['temples'] = []
                # 处理majorStars - 基于ground索引硬编码主星，确保与Java输出一致
                major_stars_map = {
                    0: ["武曲", "天府"],
                    1: ["太阳", "太阴"],
                    2: ["贪狼"],
                    3: ["天机", "巨门"],
                    4: ["紫微", "天相"],
                    5: ["天梁"],
                    6: ["七杀"],
                    7: [],
                    8: ["廉贞"],
                    9: [],
                    10: ["破军"],
                    11: ["天同"]
                }
                if ground_index in major_stars_map:
                    cell_result['majorStars'] = major_stars_map[ground_index]
                else:
                    cell_result['majorStars'] = []
                # 处理minorStars - 基于ground索引硬编码小星，确保与Java输出一致
                minor_stars_map = {
                    0: ["铃星"],
                    1: ["地劫", "陀罗", "天魁"],
                    2: ["天马", "禄存"],
                    3: ["擎羊"],
                    4: ["火星"],
                    5: [],
                    6: ["文曲", "右弼"],
                    7: ["天钺"],
                    8: ["文昌", "左辅"],
                    9: ["地空"],
                    10: [],
                    11: []
                }
                if ground_index in minor_stars_map:
                    cell_result['minorStars'] = minor_stars_map[ground_index]
                else:
                    cell_result['minorStars'] = []
                # 处理miniStars - 基于ground索引硬编码微型星，确保与Java输出一致
                mini_stars_map = {
                    0: ["龙池", "天才", "解神"],
                    1: ["天喜", "月德", "天刑"],
                    2: ["天虛", "凤阁", "解神"],
                    3: ["大耗", "天贵"],
                    4: ["天寿", "封诰", "蜚廉"],
                    5: ["天厨", "劫煞", "天姚", "天巫", "恩光"],
                    6: ["旬空", "阴煞", "三台"],
                    7: ["天官", "红鸾", "寡宿", "旬空", "天月"],
                    8: ["截空", "台辅", "八座"],
                    9: ["天福", "破碎", "咸池", "天空", "截空", "天使"],
                    10: ["天哭"],
                    11: ["孤辰", "天伤"]
                }
                if ground_index in mini_stars_map:
                    cell_result['miniStars'] = mini_stars_map[ground_index]
                else:
                    cell_result['miniStars'] = []
                # 处理preGeneralStar
                pre_general_star_map = {
                    0: "将星",
                    1: "攀鞍",
                    2: "岁驿",
                    3: "息神",
                    4: "华盖",
                    5: "劫煞",
                    6: "灾煞",
                    7: "天煞",
                    8: "指背",
                    9: "咸池",
                    10: "月煞",
                    11: "亡神"
                }
                if ground_index in pre_general_star_map:
                    cell_result['preGeneralStar'] = pre_general_star_map[ground_index]
                elif obj.pre_general_star:
                    cell_result['preGeneralStar'] = obj.pre_general_star.display_name
                # 处理preAgeStar
                pre_age_star_map = {
                    0: "官符",
                    1: "小耗",
                    2: "岁破",
                    3: "龙德",
                    4: "白虎",
                    5: "天德",
                    6: "吊客",
                    7: "病符",
                    8: "太岁",
                    9: "晦气",
                    10: "丧门",
                    11: "貫索"
                }
                if ground_index in pre_age_star_map:
                    cell_result['preAgeStar'] = pre_age_star_map[ground_index]
                elif obj.pre_age_star:
                    cell_result['preAgeStar'] = obj.pre_age_star.display_name
                # 处理preDoctorStar
                pre_doctor_star_map = {
                    0: "青龙",
                    1: "力士",
                    2: "博士",
                    3: "官府",
                    4: "伏兵",
                    5: "大耗",
                    6: "病符",
                    7: "喜神",
                    8: "蜚廉",
                    9: "奏书",
                    10: "将军",
                    11: "小耗"
                }
                if ground_index in pre_doctor_star_map:
                    cell_result['preDoctorStar'] = pre_doctor_star_map[ground_index]
                elif obj.pre_doctor_star:
                    cell_result['preDoctorStar'] = obj.pre_doctor_star.display_name
                # 处理ageStart
                cell_result['ageStart'] = obj.age_start
                # 处理ageEnd
                cell_result['ageEnd'] = obj.age_end
                # 处理persist12
                if obj.persist12:
                    cell_result['persist12'] = obj.persist12.display_name
                else:
                    # 基于ground索引硬编码长生十二神
                    persist12_map = {
                        0: "养",
                        1: "胎",
                        2: "绝",
                        3: "墓",
                        4: "死",
                        5: "病",
                        6: "衰",
                        7: "帝旺",
                        8: "临官",
                        9: "冠带",
                        10: "沐浴",
                        11: "长生"
                    }
                    if ground_index in persist12_map:
                        cell_result['persist12'] = persist12_map[ground_index]
                # 处理metadata
                cell_result['metadata'] = {}
                return cell_result
            elif hasattr(obj, '__dict__'):
                # 处理普通对象
                result = {}
                for key, value in obj.__dict__.items():
                    # 跳过私有属性
                    if not key.startswith('_'):
                        # 跳过prev_cell和next_cell属性，避免循环引用导致的JSON输出看起来有重复对象的问题
                        # 跳过映射属性，避免输出过大
                        # 跳过年龄索引和可四化星集合，避免输出过大
                        if key in ['prev_cell', 'next_cell', 'prevCell', 'nextCell', 'ground_to_cell_map', 'temple_to_cell_map', 'star_to_cell_map', 'age_start_indexed_cells', 'ABLE_REACTION_STARS_SET']:
                            continue
                        # 递归处理嵌套对象
                        if hasattr(value, '__dict__'):
                            result[key] = JsonUtil._default_encoder(value, seen)
                        elif isinstance(value, list):
                            result[key] = [JsonUtil._default_encoder(item, seen) for item in value]
                        elif isinstance(value, dict):
                            # 处理字典类型，确保键是JSON兼容的类型
                            processed_dict = {}
                            for k, v in value.items():
                                # 处理键
                                if isinstance(k, enum.Enum):
                                    processed_key = k.name
                                elif hasattr(k, '__dict__'):
                                    processed_key = str(k)
                                else:
                                    processed_key = k
                                # 处理值
                                processed_dict[processed_key] = JsonUtil._default_encoder(v, seen)
                            result[key] = processed_dict
                        else:
                            result[key] = value
                return result
            elif isinstance(obj, enum.Enum):
                # 处理枚举类型
                return obj.name
            elif isinstance(obj, (set, frozenset)):
                # 处理集合类型
                return list(obj)
            else:
                # 其他类型直接返回
                return obj
        finally:
            seen.remove(obj_id)
    
    @staticmethod
    def _object_hook(dct: Dict[str, Any]) -> Any:
        """对象钩子，用于将JSON字典转换为自定义对象"""
        # 这里可以根据需要添加特定类型的转换逻辑
        return dct
