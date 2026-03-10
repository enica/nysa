<script setup lang="ts">
import { ref } from 'vue';
import { $t } from '@/locales';
import { useNaiveForm } from '@/hooks/common/form';
import { useAuth } from '@/hooks/business/auth';

defineOptions({
  name: 'DestinySearch'
});

interface Emits {
  (e: 'reset'): void;
  (e: 'search'): void;
}

const emit = defineEmits<Emits>();
const { hasAuth } = useAuth();
const { formRef, validate, restoreValidation } = useNaiveForm();

const model = defineModel('model', { required: true });

const genderOptions = [
  { label: '男', value: '男' },
  { label: '女', value: '女' }
];

const lunarOptions = [
  { label: '农历', value: '1' },
  { label: '阳历', value: '0' }
];

async function reset() {
  await restoreValidation();
  emit('reset');
}

async function search() {
  await validate();
  emit('search');
}
</script>

<template>
  <NCard :title="$t('common.search')" :bordered="false" size="small" class="card-wrapper">
    <NForm ref="formRef" :model="model" label-placement="left" :label-width="100">
      <NGrid responsive="screen" item-responsive>
        <NFormItemGi span="24 s:12 m:6" label="名字" path="name" class="pr-24px">
          <NInput v-model:value="model.name" placeholder="请输入名字" />
        </NFormItemGi>
        
        <NFormItemGi span="24 s:12 m:6" label="年" path="year" class="pr-24px">
          <NInput type="number" v-model:value="model.year" placeholder="请输入年份" />
        </NFormItemGi>
        
        <NFormItemGi span="24 s:12 m:6" label="月" path="month" class="pr-24px">
          <NInput type="number" v-model:value="model.month" placeholder="请输入月份" />
        </NFormItemGi>
        
        <NFormItemGi span="24 s:12 m:6" label="日" path="day" class="pr-24px">
          <NInput type="number" v-model:value="model.day" placeholder="请输入日期" />
        </NFormItemGi>
        
        <NFormItemGi span="24 s:12 m:6" label="性别" path="gender" class="pr-24px">
          <NSelect
            v-model:value="model.gender"
            :options="genderOptions"
            placeholder="请选择性别"
            filterable
            clearable
          />
        </NFormItemGi>
        
        <NFormItemGi span="24 s:12 m:6" label="历法" path="lunar" class="pr-24px">
          <NSelect
            v-model:value="model.lunar"
            :options="lunarOptions"
            placeholder="请选择历法"
            filterable
            clearable
          />
        </NFormItemGi>
        
        <NFormItemGi span="24 m:9" class="pr-24px">
          <NSpace class="w-full" justify="end">
            <NButton @click="reset">
              <template #icon>
                <icon-ic-round-refresh class="text-icon" />
              </template>
              {{ $t('common.reset') }}
            </NButton>
            <NButton type="primary" ghost @click="search">
              <template #icon>
                <icon-ic-round-search class="text-icon" />
              </template>
              {{ $t('common.search') }}
            </NButton>
          </NSpace>
        </NFormItemGi>
      </NGrid>
    </NForm>
  </NCard>
</template>

<style scoped></style>