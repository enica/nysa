<script setup lang="ts">
import { reactive, onMounted, ref } from 'vue';
import { NTag } from 'naive-ui';
import { useRoute } from 'vue-router';
import { fetchCalculateZiweiById } from '@/service/api/destiny';

const route = useRoute();

// 获取URL参数中的id
const id = route.query.id;
console.log('获取到的id:', id);

// 页面加载时调用API获取命盘信息
onMounted(async () => {
  if (id) {
    try {
      const result = await fetchCalculateZiweiById(Number(id));
      console.log('API返回结果:', result);
      
      // 直接使用result，因为request函数已经转换了响应
      updateZiweiData(result.data);
    } catch (error) {
      console.error('API调用出错:', error);
    }
  }
});

// 定义ZiweiConfig类型的响应式变量
const ziweiConfig = ref<ZiweiConfig | null>(null);

// 更新命盘数据的函数
const updateZiweiData = (data: any) => {
  console.log('更新命盘数据:', data);
  
  // 检查data.config是否存在
  if (data && data.config) {
    // 将data.config的值赋给ZiweiConfig类型的变量
    ziweiConfig.value = data.config as ZiweiConfig;
    
    // 添加其他字段
    if (data.shadowLight) {
      ziweiConfig.value.shadowLight = data.shadowLight;
    }
    if (data.fiveElement) {
      ziweiConfig.value.fiveElement = data.fiveElement;
    }
    if (data.destinyMaster) {
      ziweiConfig.value.destinyMaster = data.destinyMaster;
    }
    if (data.bodyMaster) {
      ziweiConfig.value.bodyMaster = data.bodyMaster;
    }
    if (data.sonDou) {
      ziweiConfig.value.sonDou = data.sonDou;
    }
    
    const config = ziweiConfig.value;
    
    console.log('ziweiConfig:', ziweiConfig.value);
  }
};

interface ZiweiConfig {
  born_day: number;
  born_month: number;
  born_time_ground: number;
  born_year: number;
  config_type: { name: string };
  day_ground: { display_name: string };
  day_sky: { display_name: string };
  is_double_month: boolean;
  month_ground: { display_name: string };
  month_sky: { display_name: string };
  sex: { display_name: string };
  year_ground: { index: number };
  year_sky: { index: number };
  shadowLight: string;
  fiveElement: string;
  destinyMaster: string;
  bodyMaster: string;
  sonDou: number;
}

interface ZiweiBox {
  id: string;
  name: string;
  palaceNameEn: string;
  palaceNumber: number;
  earthlyBranch: string;
  heavenlyStem: string;
  mainStars: string[];
  secondaryStars: string[];
  miscellaneousStars: string[];
  majorPeriod: string;
  fourTransformations: string[];
  longevityGod: string;
  position: { row: number; col: number };
}

interface MainStar {
  starName: string;
  starNameEn: string;
  fiveElements: string;
  brightness: string;
  locatedPalace: string;
}

interface SecondaryStar {
  starName: string;
  starNameEn: string;
  type: string;
  brightness: string;
  locatedPalace: string;
}

interface FourTransformations {
  transformationLuo: string[];
  transformationQuan: string[];
  transformationKe: string[];
  transformationJi: string[];
}

interface StarSystem {
  mainStars: MainStar[];
  secondaryStars: SecondaryStar[];
  fourTransformations: FourTransformations;
}

const ziweiData = reactive<ZiweiBox[]>([
  {
    id: '1',
    name: '命宫',
    palaceNameEn: 'Life Palace',
    palaceNumber: 1,
    earthlyBranch: '戌',
    heavenlyStem: '戊',
    mainStars: ['廉贞', '天府'],
    secondaryStars: ['文昌', '文曲'],
    miscellaneousStars: ['天钺'],
    majorPeriod: '4-13岁',
    fourTransformations: ['文昌化忌'],
    longevityGod: '沐浴',
    position: { row: 1, col: 1 }
  },
  {
    id: '2',
    name: '兄弟宫',
    palaceNameEn: 'Siblings Palace',
    palaceNumber: 2,
    earthlyBranch: '亥',
    heavenlyStem: '己',
    mainStars: ['太阴'],
    secondaryStars: ['右弼', '禄存', '擎羊'],
    miscellaneousStars: ['天马'],
    majorPeriod: '14-23岁',
    fourTransformations: [],
    longevityGod: '长生',
    position: { row: 1, col: 2 }
  },
  {
    id: '3',
    name: '夫妻宫',
    palaceNameEn: 'Marriage Palace',
    palaceNumber: 3,
    earthlyBranch: '子',
    heavenlyStem: '庚',
    mainStars: ['贪狼'],
    secondaryStars: ['陀罗'],
    miscellaneousStars: ['天姚', '红鸾', '咸池'],
    majorPeriod: '24-33岁',
    fourTransformations: [],
    longevityGod: '养',
    position: { row: 1, col: 3 }
  },
  {
    id: '4',
    name: '子女宫',
    palaceNameEn: 'Children Palace',
    palaceNumber: 4,
    earthlyBranch: '丑',
    heavenlyStem: '辛',
    mainStars: ['天同', '巨门'],
    secondaryStars: ['左辅'],
    miscellaneousStars: ['天哭'],
    majorPeriod: '34-43岁',
    fourTransformations: ['天同化禄', '巨门化权'],
    longevityGod: '胎',
    position: { row: 1, col: 4 }
  },
  {
    id: '5',
    name: '父母宫',
    palaceNameEn: 'Wealth Palace',
    palaceNumber: 5,
    earthlyBranch: '寅',
    heavenlyStem: '壬',
    mainStars: ['武曲', '天相'],
    secondaryStars: ['火星', '铃星'],
    miscellaneousStars: ['天厨'],
    majorPeriod: '44-53岁',
    fourTransformations: [],
    longevityGod: '绝',
    position: { row: 2, col: 1 }
  },
  {
    id: '6',
    name: '财帛宫',
    palaceNameEn: 'Health Palace',
    palaceNumber: 6,
    earthlyBranch: '卯',
    heavenlyStem: '癸',
    mainStars: ['太阳', '天梁'],
    secondaryStars: ['地劫'],
    miscellaneousStars: ['天喜'],
    majorPeriod: '54-63岁',
    fourTransformations: [],
    longevityGod: '墓',
    position: { row: 2, col: 4 }
  },
  {
    id: '7',
    name: '福德宫',
    palaceNameEn: 'Travel Palace',
    palaceNumber: 7,
    earthlyBranch: '辰',
    heavenlyStem: '甲',
    mainStars: ['七杀'],
    secondaryStars: ['天魁'],
    miscellaneousStars: ['华盖'],
    majorPeriod: '64-73岁',
    fourTransformations: ['太阳化忌'],
    longevityGod: '死',
    position: { row: 3, col: 1 }
  },
  {
    id: '8',
    name: '疾厄宫',
    palaceNameEn: 'Friends Palace',
    palaceNumber: 8,
    earthlyBranch: '巳',
    heavenlyStem: '乙',
    mainStars: ['天机'],
    secondaryStars: ['天钺'],
    miscellaneousStars: ['天寿'],
    majorPeriod: '74-83岁',
    fourTransformations: ['天机化禄', '天梁化权'],
    longevityGod: '病',
    position: { row: 3, col: 4 }
  },
  {
    id: '9',
    name: '田宅宫',
    palaceNameEn: 'Career Palace',
    palaceNumber: 9,
    earthlyBranch: '午',
    heavenlyStem: '丙',
    mainStars: ['紫微'],
    secondaryStars: ['地空'],
    miscellaneousStars: ['龙池', '凤阁'],
    majorPeriod: '84-93岁',
    fourTransformations: ['廉贞化忌'],
    longevityGod: '衰',
    position: { row: 4, col: 1 }
  },
  {
    id: '10',
    name: '官禄宫',
    palaceNameEn: 'Property Palace',
    palaceNumber: 10,
    earthlyBranch: '未',
    heavenlyStem: '丁',
    mainStars: ['天机', '天梁'],
    secondaryStars: [],
    miscellaneousStars: ['三台', '八座'],
    majorPeriod: '94-103岁',
    fourTransformations: ['太阴化忌'],
    longevityGod: '帝旺',
    position: { row: 4, col: 2 }
  },
  {
    id: '11',
    name: '交友宫',
    palaceNameEn: 'Blessings Palace',
    palaceNumber: 11,
    earthlyBranch: '申',
    heavenlyStem: '戊',
    mainStars: ['破军'],
    secondaryStars: ['文曲'],
    miscellaneousStars: ['天福'],
    majorPeriod: '104-113岁',
    fourTransformations: ['贪狼化忌'],
    longevityGod: '临官',
    position: { row: 4, col: 3 }
  },
  {
    id: '12',
    name: '迁移宫',
    palaceNameEn: 'Parents Palace',
    palaceNumber: 12,
    earthlyBranch: '酉',
    heavenlyStem: '己',
    mainStars: ['廉贞', '天府'],
    secondaryStars: ['文昌', '左辅'],
    miscellaneousStars: ['天贵'],
    majorPeriod: '114-123岁',
    fourTransformations: ['武曲化科'],
    longevityGod: '冠带',
    position: { row: 4, col: 4 }
  }
]);

const starSystem = reactive<StarSystem>({
  mainStars: [
    {
      starName: "廉贞",
      starNameEn: "Upright Star",
      fiveElements: "火",
      brightness: "平",
      locatedPalace: "命宫"
    },
    {
      starName: "天府",
      starNameEn: "Heavenly Mansion",
      fiveElements: "土",
      brightness: "庙",
      locatedPalace: "命宫"
    },
    {
      starName: "太阴",
      starNameEn: "Lunar Star",
      fiveElements: "水",
      brightness: "庙",
      locatedPalace: "兄弟宫"
    },
    {
      starName: "贪狼",
      starNameEn: "Wolf Star",
      fiveElements: "水木",
      brightness: "平",
      locatedPalace: "夫妻宫"
    },
    {
      starName: "天同",
      starNameEn: "Harmony Star",
      fiveElements: "水",
      brightness: "庙",
      locatedPalace: "子女宫"
    },
    {
      starName: "巨门",
      starNameEn: "Dark Gate",
      fiveElements: "水",
      brightness: "平",
      locatedPalace: "子女宫"
    },
    {
      starName: "武曲",
      starNameEn: "Martial Star",
      fiveElements: "金",
      brightness: "平",
      locatedPalace: "财帛宫"
    },
    {
      starName: "天相",
      starNameEn: "Prime Minister",
      fiveElements: "水",
      brightness: "庙",
      locatedPalace: "财帛宫"
    },
    {
      starName: "太阳",
      starNameEn: "Solar Star",
      fiveElements: "火",
      brightness: "庙",
      locatedPalace: "疾厄宫"
    },
    {
      starName: "天梁",
      starNameEn: "Heavenly Beam",
      fiveElements: "土",
      brightness: "庙",
      locatedPalace: "疾厄宫"
    },
    {
      starName: "七杀",
      starNameEn: "Seven Killings",
      fiveElements: "金",
      brightness: "庙",
      locatedPalace: "迁移宫"
    },
    {
      starName: "天机",
      starNameEn: "Heavenly Pivot",
      fiveElements: "木",
      brightness: "旺",
      locatedPalace: "交友宫"
    },
    {
      starName: "紫微",
      starNameEn: "Purple Emperor",
      fiveElements: "土",
      brightness: "庙",
      locatedPalace: "官禄宫"
    },
    {
      starName: "破军",
      starNameEn: "Army Breaker",
      fiveElements: "水",
      brightness: "旺",
      locatedPalace: "福德宫"
    }
  ],
  
  secondaryStars: [
    {
      starName: "文昌",
      starNameEn: "Civil Excellence",
      type: "auspicious",
      brightness: "庙",
      locatedPalace: "命宫"
    },
    {
      starName: "文曲",
      starNameEn: "Literary Excellence",
      type: "auspicious",
      brightness: "庙",
      locatedPalace: "命宫"
    },
    {
      starName: "右弼",
      starNameEn: "Right Minister",
      type: "auspicious",
      brightness: "庙",
      locatedPalace: "兄弟宫"
    },
    {
      starName: "禄存",
      starNameEn: "Wealth Store",
      type: "auspicious",
      brightness: "庙",
      locatedPalace: "兄弟宫"
    },
    {
      starName: "擎羊",
      starNameEn: "Sheep Horn",
      type: "malefic",
      brightness: "庙",
      locatedPalace: "兄弟宫"
    },
    {
      starName: "陀罗",
      starNameEn: "Spinning Top",
      type: "malefic",
      brightness: "庙",
      locatedPalace: "夫妻宫"
    },
    {
      starName: "左辅",
      starNameEn: "Left Minister",
      type: "auspicious",
      brightness: "庙",
      locatedPalace: "子女宫"
    },
    {
      starName: "火星",
      starNameEn: "Fire Star",
      type: "malefic",
      brightness: "庙",
      locatedPalace: "财帛宫"
    },
    {
      starName: "铃星",
      starNameEn: "Bell Star",
      type: "malefic",
      brightness: "庙",
      locatedPalace: "财帛宫"
    },
    {
      starName: "地劫",
      starNameEn: "Earthly Pit",
      type: "malefic",
      brightness: "庙",
      locatedPalace: "疾厄宫"
    },
    {
      starName: "天魁",
      starNameEn: "Heavenly Noble",
      type: "auspicious",
      brightness: "庙",
      locatedPalace: "迁移宫"
    },
    {
      starName: "天钺",
      starNameEn: "Heavenly Support",
      type: "auspicious",
      brightness: "庙",
      locatedPalace: "交友宫"
    },
    {
      starName: "地空",
      starNameEn: "Earthly Void",
      type: "malefic",
      brightness: "庙",
      locatedPalace: "官禄宫"
    }
  ],
  
  fourTransformations: {
    transformationLuo: ["天机"],
    transformationQuan: ["天梁"],
    transformationKe: ["武曲"],
    transformationJi: ["太阴"]
  }
});

const getStarBrightness = (starName: string): string => {
  // 直接遍历查找主星
  for (let i = 0; i < starSystem.mainStars.length; i++) {
    if (starSystem.mainStars[i].starName === starName) {
      return starSystem.mainStars[i].brightness;
    }
  }
  
  // 查找辅星
  for (let i = 0; i < starSystem.secondaryStars.length; i++) {
    if (starSystem.secondaryStars[i].starName === starName) {
      return starSystem.secondaryStars[i].brightness;
    }
  }
  
  return '';
};

const getTransformationValue = (palaceName: string, type: string): string => {
  const transformationMap: { [key: string]: string[] } = {
    '禄': starSystem.fourTransformations.transformationLuo,
    '权': starSystem.fourTransformations.transformationQuan,
    '科': starSystem.fourTransformations.transformationKe,
    '忌': starSystem.fourTransformations.transformationJi
  };
  const stars = transformationMap[type] || [];
  const mainStar = stars.find(star => {
    const mainStarData = starSystem.mainStars.find(s => s.starName === star);
    return mainStarData && mainStarData.locatedPalace === palaceName;
  });
  return mainStar ? type : '';
};

const getFlowYears = (palaceNumber: number): number[] => {
  const baseYear = [1, 13, 25, 37, 49];
  return baseYear.map(year => year );
};
</script>

<template>
  <div class="ziwei-container">
    <div class="ziwei-grid">
        <!-- 第一行 -->
        <div class="grid-cell cell-1-1">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[0].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[0].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[0].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[0].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[0].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[0].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[0].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[0].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[0].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[0].name, '禄') }">{{ getTransformationValue(ziweiData[0].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[0].name, '权') }">{{ getTransformationValue(ziweiData[0].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[0].name, '科') }">{{ getTransformationValue(ziweiData[0].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[0].name, '忌') }">{{ getTransformationValue(ziweiData[0].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[0].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[0].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[0].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[0].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[0].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[0].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>
        <div class="grid-cell cell-1-2">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[1].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[1].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[1].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[1].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[1].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[1].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[1].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[1].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[1].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[1].name, '禄') }">{{ getTransformationValue(ziweiData[1].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[1].name, '权') }">{{ getTransformationValue(ziweiData[1].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[1].name, '科') }">{{ getTransformationValue(ziweiData[1].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[1].name, '忌') }">{{ getTransformationValue(ziweiData[1].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[1].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[1].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[1].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[1].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[1].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[1].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>
        <div class="grid-cell cell-1-3">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[2].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[2].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[2].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[2].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[2].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[2].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[2].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[2].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[2].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[2].name, '禄') }">{{ getTransformationValue(ziweiData[2].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[2].name, '权') }">{{ getTransformationValue(ziweiData[2].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[2].name, '科') }">{{ getTransformationValue(ziweiData[2].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[2].name, '忌') }">{{ getTransformationValue(ziweiData[2].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[2].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[2].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[2].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[2].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[2].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[2].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>
        <div class="grid-cell cell-1-4">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[3].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[3].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[3].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[3].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[3].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[3].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[3].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[3].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[3].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[3].name, '禄') }">{{ getTransformationValue(ziweiData[3].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[3].name, '权') }">{{ getTransformationValue(ziweiData[3].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[3].name, '科') }">{{ getTransformationValue(ziweiData[3].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[3].name, '忌') }">{{ getTransformationValue(ziweiData[3].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[3].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[3].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[3].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[3].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[3].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[3].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- 第二行 -->
        <div class="grid-cell cell-2-1">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[4].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[4].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[4].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[4].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[4].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[4].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[4].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[4].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[4].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[4].name, '禄') }">{{ getTransformationValue(ziweiData[4].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[4].name, '权') }">{{ getTransformationValue(ziweiData[4].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[4].name, '科') }">{{ getTransformationValue(ziweiData[4].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[4].name, '忌') }">{{ getTransformationValue(ziweiData[4].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[4].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[4].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[4].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[4].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[4].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[4].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>
        <div class="grid-cell cell-2-2-3-3">
          <div class="center-content">
            <div class="center-row row-1">
              <div class="center-title">命主信息</div>
            </div>
            <div class="center-row row-2">
              <div class="info-text">姓名:  {{ ziweiConfig?.shadowLight || '阳' }} {{ ziweiConfig?.sex || '女' }} {{ ziweiConfig?.fiveElement || '金四局1' }}</div>
            </div>
            <div class="center-row row-3"></div>
            <div class="center-row row-4">
              <div class="info-text info-row info-row-3">
                <span></span>
                <span>农历：乙酉年九月初四日 午时</span>
                <span></span>
              </div>
            </div>
            <div class="center-row row-5">
              <div class="info-text info-row info-row-3">
                <span></span>
                <span>命主:廉贞  身主:天同</span>
                <span></span>
              </div>
            </div>
            <div class="center-row row-6">
              <div class="info-text info-row info-row-3">
                <span></span>
                <span>乙酉 乙酉  癸亥 癸亥</span>
                <span></span>
              </div>
            </div>
            <div class="center-row row-7">
              <div class="info-text">出生后9年6月17天八字起运</div>
            </div>
            <div class="center-row row-8"></div>
            <div class="center-row row-9">
              <div class="info-text info-small info-years">
                <span>11岁 </span>
                <span class="year-space"></span>
                <span>21岁 </span>
                <span class="year-space"></span>
                <span>31岁 </span>
                <span class="year-space"></span>
                <span>41岁 </span>
                <span class="year-space"></span>
                <span>51岁 </span>
                <span class="year-space"></span>
                <span>61岁 </span>
                <span class="year-space"></span>
                <span>71岁 </span>
                <span class="year-space"></span>
                <span>81虚</span>
              </div>
            </div>
            <div class="center-row row-10">
              <div class="info-text info-small info-years">
                <span>2015</span>
                <span class="year-space"></span>
                <span>2025</span>
                <span class="year-space"></span>
                <span>2035</span>
                <span class="year-space"></span>
                <span>2045</span>
                <span class="year-space"></span>
                <span>2055</span>
                <span class="year-space"></span>
                <span>2065</span>
                <span class="year-space"></span>
                <span>2075</span>
                <span class="year-space"></span>
                <span>2085</span>
              </div>
            </div>
            <div class="center-row row-11">
              <div class="button-group">
                <NTag type="success" class="action-button">时上</NTag>
                <NTag type="warning" class="action-button">时下</NTag>
                <NTag type="info" class="action-button">解命盘</NTag>
              </div>
            </div>
          </div>
        </div>
        <div class="grid-cell cell-2-4">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[5].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[5].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[5].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[5].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[5].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[5].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[5].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[5].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[5].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[5].name, '禄') }">{{ getTransformationValue(ziweiData[5].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[5].name, '权') }">{{ getTransformationValue(ziweiData[5].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[5].name, '科') }">{{ getTransformationValue(ziweiData[5].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[5].name, '忌') }">{{ getTransformationValue(ziweiData[5].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[5].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[5].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[5].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[5].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[5].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[5].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- 第三行 -->
        <div class="grid-cell cell-3-1">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[6].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[6].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[6].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[6].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[6].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[6].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[6].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[6].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[6].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[6].name, '禄') }">{{ getTransformationValue(ziweiData[6].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[6].name, '权') }">{{ getTransformationValue(ziweiData[6].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[6].name, '科') }">{{ getTransformationValue(ziweiData[6].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[6].name, '忌') }">{{ getTransformationValue(ziweiData[6].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[6].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[6].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[6].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[6].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[6].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[6].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>
        <div class="grid-cell cell-3-4">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[7].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[7].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[7].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[7].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[7].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[7].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[7].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[7].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[7].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[7].name, '禄') }">{{ getTransformationValue(ziweiData[7].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[7].name, '权') }">{{ getTransformationValue(ziweiData[7].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[7].name, '科') }">{{ getTransformationValue(ziweiData[7].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[7].name, '忌') }">{{ getTransformationValue(ziweiData[7].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[7].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[7].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[7].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[7].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[7].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[7].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>

        <!-- 第四行 -->
        <div class="grid-cell cell-4-1">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[8].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[8].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[8].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[8].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[8].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[8].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[8].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[8].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[8].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[8].name, '禄') }">{{ getTransformationValue(ziweiData[8].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[8].name, '权') }">{{ getTransformationValue(ziweiData[8].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[8].name, '科') }">{{ getTransformationValue(ziweiData[8].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[8].name, '忌') }">{{ getTransformationValue(ziweiData[8].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[8].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[8].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[8].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[8].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[8].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[8].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>
        <div class="grid-cell cell-4-2">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[9].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[9].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[9].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[9].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[9].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[9].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[9].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[9].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[9].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[9].name, '禄') }">{{ getTransformationValue(ziweiData[9].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[9].name, '权') }">{{ getTransformationValue(ziweiData[9].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[9].name, '科') }">{{ getTransformationValue(ziweiData[9].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[9].name, '忌') }">{{ getTransformationValue(ziweiData[9].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[9].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[9].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[9].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[9].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[9].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[9].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>
        <div class="grid-cell cell-4-3">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[10].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[10].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[10].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[10].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[10].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[10].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[10].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[10].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[10].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[10].name, '禄') }">{{ getTransformationValue(ziweiData[10].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[10].name, '权') }">{{ getTransformationValue(ziweiData[10].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[10].name, '科') }">{{ getTransformationValue(ziweiData[10].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[10].name, '忌') }">{{ getTransformationValue(ziweiData[10].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[10].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[10].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[10].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[10].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[10].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[10].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>
        <div class="grid-cell cell-4-4">
          <div class="box-layout">
            <div class="box-top">
              <div class="top-col">
                <div class="star-row-layout">
                  <div class="star-row">
                    <div v-for="star in ziweiData[11].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[11].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                    <div v-for="star in ziweiData[11].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[0] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[11].mainStars" :key="star" class="star-position main-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[11].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                    <div v-for="star in ziweiData[11].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-char">{{ star[1] }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <div v-for="star in ziweiData[11].mainStars" :key="star" class="star-position main-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[11].secondaryStars" :key="star" class="star-position secondary-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                    <div v-for="star in ziweiData[11].miscellaneousStars" :key="star" class="star-position miscellaneous-star">
                      <span class="star-brightness">{{ getStarBrightness(star) }}</span>
                    </div>
                  </div>
                  <div class="star-row">
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[11].name, '禄') }">{{ getTransformationValue(ziweiData[11].name, '禄') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[11].name, '权') }">{{ getTransformationValue(ziweiData[11].name, '权') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[11].name, '科') }">{{ getTransformationValue(ziweiData[11].name, '科') }}</span>
                    <span class="transformation-item" :class="{ active: getTransformationValue(ziweiData[11].name, '忌') }">{{ getTransformationValue(ziweiData[11].name, '忌') }}</span>
                  </div>
                </div>
              </div>
            </div>
            <div class="box-middle">
              <div class="flow-years">
                <span v-for="year in getFlowYears(ziweiData[11].palaceNumber)" :key="year" class="flow-year">{{ year }}</span>
              </div>
              <div class="body-palace">身宫</div>
            </div>
            <div class="box-bottom">
              <div class="bottom-left">
                <div class="longevity-god">{{ ziweiData[11].longevityGod }}</div>
              </div>
              <div class="bottom-center">
                <div class="major-period">{{ ziweiData[11].majorPeriod }}</div>
                <div class="palace-name">{{ ziweiData[11].name }}</div>
              </div>
              <div class="bottom-right">
                <div class="stem-branch">{{ ziweiData[11].heavenlyStem }}</div>
                <div class="stem-branch">{{ ziweiData[11].earthlyBranch }}</div>
              </div>
            </div>
          </div>
        </div>
      </div>
  </div>
</template>

<style scoped>
.ziwei-container {
  padding: 8px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
  box-sizing: border-box;
  overflow: hidden;
}

/* 使用CSS Grid实现四行四列布局 */
.ziwei-grid {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr 1fr;
  grid-template-rows: 22vh 22vh 22vh 22vh;
  gap: 4px;
  width: 100%;
  height: 88vh;
  box-sizing: border-box;
}

/* 网格单元格样式 */
.grid-cell {
  padding: 6px;
  background: linear-gradient(145deg, #f0f4ff, #e6eeff);
  border: 1px solid #e0e7ff;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  cursor: pointer;
  transition: all 0.3s ease;
  box-sizing: border-box;
  overflow: hidden;
}

.grid-cell:hover {
  box-shadow: 0 4px 6px rgba(102, 126, 234, 0.3);
  border-color: #667eea;
}

/* 单元格位置定义 */
.cell-1-1 { grid-area: 1 / 1 / 2 / 2; }
.cell-1-2 { grid-area: 1 / 2 / 2 / 3; }
.cell-1-3 { grid-area: 1 / 3 / 2 / 4; }
.cell-1-4 { grid-area: 1 / 4 / 2 / 5; }

.cell-2-1 { grid-area: 2 / 1 / 3 / 2; }
.cell-2-2-3-3 { grid-area: 2 / 2 / 4 / 4; }
.cell-2-4 { grid-area: 2 / 4 / 3 / 5; }

.cell-3-1 { grid-area: 3 / 1 / 4 / 2; }
.cell-3-4 { grid-area: 3 / 4 / 4 / 5; }

.cell-4-1 { grid-area: 4 / 1 / 5 / 2; }
.cell-4-2 { grid-area: 4 / 2 / 5 / 3; }
.cell-4-3 { grid-area: 4 / 3 / 5 / 4; }
.cell-4-4 { grid-area: 4 / 4 / 5 / 5; }

/* 中间大框样式 */
.cell-2-2-3-3 {
  padding: 6px;
  background: linear-gradient(145deg, #f8faff, #e8f0ff);
  border: 2px solid #d4e1ff;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  overflow: hidden;
  box-sizing: border-box;
}

.center-content {
  display: flex;
  flex-direction: column;
  height: 100%;
  gap: 0;
  overflow: hidden;
}

.center-row {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 100%;
  box-sizing: border-box;
}

.row-1 {
  flex: 0 0 14%;
}

.row-2 {
  flex: 0 0 10%;
}

.row-3 {
  flex: 0 0 5%;
}

.row-4 {
  flex: 0 0 10%;
}

.row-5 {
  flex: 0 0 10%;
}

.row-6 {
  flex: 0 0 10%;
}

.row-7 {
  flex: 0 0 10%;
}

.row-8 {
  flex: 0 0 5%;
}

.row-9 {
  flex: 0 0 4%;
}

.row-10 {
  flex: 0 0 3%;
}

.row-11 {
  flex: 0 0 6%;
}

.center-title {
  font-size: 12px;
  font-weight: bold;
  color: #667eea;
  text-align: center;
  box-sizing: border-box;
}

.info-text {
  font-size: 9px;
  color: #333;
  text-align: center;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  width: 100%;
  padding: 0;
  box-sizing: border-box;
}

/* 分割布局 - 与第四行对齐 */
.info-split {
  display: flex;
  justify-content: space-between;
  width: 100%;
  padding: 0 6px;
  box-sizing: border-box;
}

.info-split span {
  flex: 1;
  text-align: center;
}

.info-split span:first-child {
  text-align: left;
}

.info-split span:last-child {
  text-align: right;
}

/* 四字布局 - 与第四行对齐 */
.info-four {
  display: flex;
  justify-content: space-between;
  width: 100%;
  padding: 0 6px;
  box-sizing: border-box;
}

.info-four span {
  flex: 1;
  text-align: center;
}

.info-four span:first-child {
  text-align: left;
}

.info-four span:last-child {
  text-align: right;
}

/* 四列对齐布局 - 统一第四、五、六行 */
.info-align-4 {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr 1fr;
  width: 100%;
  padding: 0 6px;
  box-sizing: border-box;
}

.info-align-4 .col-1 {
  text-align: left;
}

.info-align-4 .col-2 {
  text-align: center;
}

.info-align-4 .col-3 {
  text-align: center;
}

.info-align-4 .col-4 {
  text-align: right;
}

/* 居中对齐 - 第四行，与第五六行中间两列对齐 */
.info-align-center {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr 1fr;
  width: 100%;
  padding: 0 6px;
  box-sizing: border-box;
}

.info-align-center span {
  grid-column: 2 / 4;
  text-align: center;
}

/* 统一行布局 - 第四、五、六行 */
.info-row {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr;
  width: 100%;
  padding: 0 6px;
  box-sizing: border-box;
}

/* 三行元素 */
.info-row-3 span {
  text-align: center;
}

.info-row-3 span:first-child {
  text-align: left;
}

.info-row-3 span:last-child {
  text-align: right;
}

/* 单行文本 - 与第四行对齐 */
.info-single {
  display: flex;
  justify-content: flex-start;
  width: 100%;
  padding: 0 6px;
  box-sizing: border-box;
}

/* 小字体 */
.info-small {
  font-size: 7px;
}

/* 年龄分布 - 与第四行对齐 */
.info-ages {
  display: flex;
  justify-content: space-between;
  width: 100%;
  padding: 0 6px;
  box-sizing: border-box;
}

/* 年份分布 - 与第四行对齐 */
.info-years {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  padding: 0 6px;
  box-sizing: border-box;
}

.year-space {
  width: 4px;
}

.button-group {
  display: flex;
  gap: 4px;
  justify-content: center;
  width: 100%;
}

.action-button {
  font-size: 9px;
  padding: 2px 6px;
  cursor: pointer;
}

.box-title {
  font-size: 18px;
  font-weight: bold;
  color: #333;
  text-align: center;
  margin-bottom: 8px;
}

.box-stars {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
  justify-content: center;
}

.star-tag {
  font-size: 12px;
}

.detail-modal {
  max-width: 400px;
}

.detail-content {
  margin-bottom: 16px;
}

.detail-label {
  font-weight: bold;
  color: #667eea;
  margin-bottom: 8px;
}

.detail-text {
  color: #666;
  line-height: 1.6;
  margin: 0;
}

.detail-stars {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

@media (max-width: 768px) {
  .ziwei-container {
    padding: 6px;
    overflow: hidden;
  }

  .ziwei-grid {
    grid-template-rows: 22vh 22vh 22vh 22vh;
    height: 88vh;
    gap: 4px;
  }

  .grid-cell {
    padding: 4px;
    overflow: hidden;
  }

  .cell-2-2-3-3 {
    padding: 4px;
  }

  .center-title {
    font-size: 10px;
  }

  .info-text {
    font-size: 8px;
  }

  .info-small {
    font-size: 7px;
  }

  .year-space {
    width: 3px;
  }

  .row-9 {
    flex: 0 0 10%;
  }

  .row-10 {
    flex: 0 0 6%;
  }

  .action-button {
    font-size: 8px;
    padding: 2px 4px;
  }

  .box-layout {
    padding: 0px;
    gap: 1px;
  }

  .box-top {
    gap: 2px;
  }

  .star-item {
    font-size: 8px;
    padding: 1px 2px;
  }

  .star-type-item {
    font-size: 7px;
    padding: 1px 1px;
  }

  .transformation-item {
    font-size: 9px;
    text-align: left;
  }

  .flow-year {
    font-size: 8px;
    padding: 1px 2px;
  }

  .body-palace {
    font-size: 8px;
  }

  .longevity-god {
    font-size: 9px;
    writing-mode: vertical-rl;
    text-orientation: upright;
  }

  .major-period {
    font-size: 8px;
  }

  .palace-name {
    font-size: 11px;
    color: #ff0000;
  }

  .stem-branch {
    font-size: 11px;
    font-weight: bold;
  }
}

.box-content {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  height: 100%;
  padding: 4px;
  box-sizing: border-box;
}

.box-name {
  font-size: 10px;
  font-weight: bold;
  color: #333;
  text-align: center;
  margin-bottom: 2px;
}

.box-stars {
  display: flex;
  flex-wrap: wrap;
  gap: 2px;
  justify-content: center;
  align-items: center;
}

.star-text {
  font-size: 9px;
  color: #666;
  padding: 1px 3px;
  background: #f0f4ff;
  border-radius: 2px;
  white-space: nowrap;
}

.box-period {
  font-size: 8px;
  color: #999;
  text-align: center;
  margin-top: 2px;
  font-style: italic;
}

.box-layout {
  display: flex;
  flex-direction: column;
  height: 100%;
  padding: 0px;
  gap: 1px;
  box-sizing: border-box;
}

.box-top {
  display: flex;
  flex: 0 0 40%;
  gap: 2px;
  box-sizing: border-box;
}

.top-col {
  display: flex;
  flex-direction: column;
  padding: 1px;
  box-sizing: border-box;
}

.top-col:nth-child(1) {
  flex: 0 0 65%;
}

.top-col:nth-child(2) {
  flex: 0 0 35%;
}

.star-row-layout {
  display: flex;
  flex-direction: column;
  gap: 0px;
  height: 100%;
  justify-content: flex-start;
  padding: 0px;
  box-sizing: border-box;
}

.star-row:first-child {
  justify-content: flex-start;
  align-items: flex-start;
  height: 10px;
  margin: 0;
}

.star-row {
  display: flex;
  gap: 0px;
  justify-content: flex-start;
  align-items: center;
  flex-wrap: nowrap;
  overflow: hidden;
}

.star-char {
  font-size: 8px;
  color: #333;
  text-align: left;
  white-space: nowrap;
}

.main-star .star-char {
  color: red;
}

.miscellaneous-star .star-char {
  color: green;
}

.star-position {
  min-width: 0px;
  display: flex;
  justify-content: flex-start;
  align-items: center;
  text-align: left;
  flex-shrink: 1;
}

.star-column {
  display: flex;
  flex-direction: column;
  gap: 1px;
  height: 100%;
  justify-content: flex-start;
}

.star-item {
  font-size: 8px;
  color: #333;
  padding: 1px 2px;
  background: #f0f4ff;
  border-radius: 2px;
  white-space: nowrap;
  text-align: center;
}

.star-type-column {
  display: flex;
  flex-direction: column;
  gap: 1px;
  height: 100%;
  justify-content: flex-start;
}

.star-type-item {
  font-size: 7px;
  color: #999;
  padding: 1px 2px;
  text-align: center;
  white-space: nowrap;
}

.star-brightness {
  font-size: 7px;
  color: #999;
  text-align: center;
  white-space: nowrap;
}

.transformation-item {
  font-size: 9px;
  color: #666;
  text-align: left;
  white-space: nowrap;
}

.transformation-item.active {
  color: #fff;
  background-color: #ff4d4f;
}

.box-middle {
  display: flex;
  flex-direction: column;
  flex: 0 0 20%;
  gap: 1px;
  align-items: center;
  justify-content: center;
}

.flow-years {
  display: flex;
  gap: 2px;
  justify-content: center;
  align-items: center;
  flex-wrap: wrap;
}

.flow-year {
  font-size: 8px;
  color: #666;
  padding: 1px 2px;
  white-space: nowrap;
}

.body-palace {
  font-size: 8px;
  color: #999;
  text-align: center;
  font-style: italic;
}

.box-bottom {
  display: flex;
  flex: 0 0 35%;
  gap: 2px;
}

.bottom-left {
  display: flex;
  flex: 0 0 20%;
  align-items: flex-end;
  justify-content: center;
}

.longevity-god {
  font-size: 9px;
  color: #667eea;
  font-weight: bold;
  text-align: center;
  white-space: nowrap;
  writing-mode: vertical-rl;
  text-orientation: upright;
}

.bottom-center {
  display: flex;
  flex-direction: column;
  flex: 0 0 50%;
  align-items: center;
  justify-content: flex-end;
  gap: 2px;
}

.major-period {
  font-size: 8px;
  color: #666;
  text-align: center;
  white-space: nowrap;
}

.palace-name {
  font-size: 11px;
  color: #ff0000;
  font-weight: bold;
  text-align: center;
  white-space: nowrap;
}

.bottom-right {
  display: flex;
  flex-direction: column;
  flex: 0 0 30%;
  align-items: center;
  justify-content: flex-end;
  gap: 2px;
}

.stem-branch {
  font-size: 11px;
  color: #666;
  font-weight: bold;
  text-align: center;
  white-space: nowrap;
}
</style>
