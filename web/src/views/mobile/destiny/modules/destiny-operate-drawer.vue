<script setup lang="ts">
import { computed, reactive, ref, watch } from 'vue';
import { useFormRules, useNaiveForm } from '@/hooks/common/form';
import { fetchCreateDestiny, fetchUpdateDestiny } from '@/service/api';
import { $t } from '@/locales';

defineOptions({
  name: 'DestinyOperateDrawer'
});

interface Props {
  /** the type of operation */
  operateType: NaiveUI.TableOperateType;
  /** the edit row data */
  rowData?: Api.Destiny.Destiny | null;
}

const props = defineProps<Props>();

interface Emits {
  (e: 'submitted'): void;
}

const emit = defineEmits<Emits>();

const visible = defineModel<boolean>('visible', {
  default: false
});

const { formRef, validate, restoreValidation } = useNaiveForm();
const { defaultRequiredRule } = useFormRules();

const title = computed(() => {
  const titles: Record<NaiveUI.TableOperateType, string> = {
    add: '添加命运',
    edit: '编辑命运'
  };
  return titles[props.operateType];
});

const model: Api.Destiny.DestinyUpdateParams = reactive(createDefaultModel());

function createDefaultModel(): Api.Destiny.DestinyUpdateParams {
  return {
    name: '',
    gender: '男',
    // 历法
    lunar: '1',
    // 农历
    year: 2000,
    month: 1,
    day: 1,
    hour: 0,
    isLeapMonth: 0,
    // 阳历
    solar_year: 2000,
    solar_month: 1,
    solar_day: 1
  };
}



const genderOptions = [
  { label: '男', value: '男' },
  { label: '女', value: '女' }
];

const lunarOptions = [
  { label: '农历', value: '1' },
  { label: '阳历', value: '0' }
];



type RuleKey = Extract<keyof Api.Destiny.DestinyUpdateParams, 'name' | 'year' | 'month' | 'day' | 'hour' | 'solar_year' | 'solar_month' | 'solar_day' | 'gender' | 'lunar'>;

const rules = ref<Record<RuleKey, App.Global.FormRule>>({
  name: defaultRequiredRule,
  gender: defaultRequiredRule,
  lunar: defaultRequiredRule,
  year: defaultRequiredRule,
  month: defaultRequiredRule,
  day: defaultRequiredRule,
  hour: defaultRequiredRule,
  solar_year: defaultRequiredRule,
  solar_month: defaultRequiredRule,
  solar_day: defaultRequiredRule
});

function handleInitModel() {
  Object.assign(model, createDefaultModel());

  if (props.operateType === 'edit' && props.rowData) {
    Object.assign(model, props.rowData);
  }
}

function closeDrawer() {
  visible.value = false;
}

async function handleSubmit() {
  await validate();
  
  if (props.operateType === 'add') {
    const { error } = await fetchCreateDestiny(model);
    if (!error) {
      window.$message?.success($t('common.addSuccess'));
    }
  } else if (props.operateType === 'edit') {
    const { error } = await fetchUpdateDestiny(model);
    if (!error) {
      window.$message?.success($t('common.updateSuccess'));
    }
  }

  closeDrawer();
  emit('submitted');
}

watch(visible, () => {
  if (visible.value) {
    handleInitModel();
    restoreValidation();
  }
});
</script>

<template>
  <NModal v-model:show="visible" preset="dialog" :title="title">
    <NForm
      ref="formRef"
      :model="model"
      :rules="rules"
      label-placement="left"
      label-width="auto"
      require-mark-placement="right-hanging"
      size="medium"
      class="max-w-150"
    >
      <!-- 第一段：基本信息 -->
      <div class="form-section">
        <NFormItem label="名字" path="name">
          <NInput v-model:value="model.name" placeholder="请输入名字" />
        </NFormItem>
        
        <NFormItem label="性别" path="gender">
          <NSelect
            v-model:value="model.gender"
            :options="genderOptions"
            placeholder="请选择性别"
          />
        </NFormItem>
        
        <NFormItem label="历法" path="lunar">
          <NSelect
            v-model:value="model.lunar"
            :options="lunarOptions"
            placeholder="请选择历法"
          />
        </NFormItem>
      </div>
      
      <!-- 第二段：农历出生日期 -->
      <div v-if="model.lunar === '1'" class="form-section">
        <div class="calendar-fields">
          <NFormItem label="年" path="year">
            <NInput type="number" v-model:value="model.year" placeholder="请输入年份" />
          </NFormItem>
          
          <NFormItem label="月" path="month">
            <NInput type="number" v-model:value="model.month" placeholder="请输入月份" />
          </NFormItem>
          
          <NFormItem label="日" path="day">
            <NInput type="number" v-model:value="model.day" placeholder="请输入日期" />
          </NFormItem>
          
          <NFormItem label="时" path="hour">
            <NInput type="number" v-model:value="model.hour" placeholder="请输入小时" />
          </NFormItem>
          
          <NFormItem label="是否闰月" path="isLeapMonth">
            <NRadioGroup v-model:value="model.isLeapMonth">
              <NRadio :value="0">否</NRadio>
              <NRadio :value="1">是</NRadio>
            </NRadioGroup>
          </NFormItem>
        </div>
      </div>
      
      <!-- 第三段：阳历出生日期 -->
      <div v-else-if="model.lunar === '0'" class="form-section">
        <div class="calendar-fields">
          <NFormItem label="年" path="solar_year">
            <NInput type="number" v-model:value="model.solar_year" placeholder="请输入年份" />
          </NFormItem>
          
          <NFormItem label="月" path="solar_month">
            <NInput type="number" v-model:value="model.solar_month" placeholder="请输入月份" />
          </NFormItem>
          
          <NFormItem label="日" path="solar_day">
            <NInput type="number" v-model:value="model.solar_day" placeholder="请输入日期" />
          </NFormItem>
          
          <NFormItem label="时" path="hour">
            <NInput type="number" v-model:value="model.hour" placeholder="请输入小时" />
          </NFormItem>
        </div>
      </div>
      

    </NForm>
    
    <template #action>
      <NSpace>
        <NButton @click="closeDrawer">取消</NButton>
        <NButton type="primary" @click="handleSubmit">保存</NButton>
      </NSpace>
    </template>
  </NModal>
</template>

<style scoped>
.form-section {
  margin-bottom: 16px;
  padding: 16px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  background-color: #f9f9f9;
}

.mb-4 {
  margin-bottom: 16px;
}

.calendar-fields {
  padding: 16px 0;
}

.calendar-fields .n-form-item {
  margin-bottom: 16px;
}
</style>