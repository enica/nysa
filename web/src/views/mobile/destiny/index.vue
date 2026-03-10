<script setup lang="tsx">
import { NButton, NTag } from 'naive-ui';
import { watch } from 'vue';
import { fetchBatchDeleteDestiny, fetchGetDestinyList } from '@/service/api';
import { $t } from '@/locales';
import { useAppStore } from '@/store/modules/app';
import { useTable, useTableOperate } from '@/hooks/common/table';
import { useAuth } from '@/hooks/business/auth';
import DestinyOperateDrawer from './modules/destiny-operate-drawer.vue';
import DestinySearch from './modules/destiny-search.vue';

const appStore = useAppStore();

const { columns, columnChecks, data, getData, loading, mobilePagination, searchParams, resetSearchParams } = useTable({
  apiFn: fetchGetDestinyList,
  showTotal: true,
  apiParams: {
    current: 1,
    size: 10,
    name: null,
    year: null,
    month: null,
    day: null,
    gender: null,
    lunar: null
  },
  columns: () => [
    {
      type: 'selection',
      align: 'center',
      width: 48
    },
    {
      key: 'index',
      title: $t('common.index'),
      align: 'center',
      width: 64
    },
    {
      key: 'name',
      title: '名字',
      align: 'center',
      width: 100
    },
    {
      key: 'year',
      title: '年',
      align: 'center',
      width: 80
    },
    {
      key: 'month',
      title: '月',
      align: 'center',
      width: 80
    },
    {
      key: 'day',
      title: '日',
      align: 'center',
      width: 80
    },
    {
      key: 'isLeapMonth',
      title: '闰月',
      align: 'center',
      width: 80,
      render: row => {
        return row.isLeapMonth === 1 ? '是' : '否';
      }
    },
    {
      key: 'bornTimeGround',
      title: '出生地支',
      align: 'center',
      width: 100
    },
    {
      key: 'configType',
      title: '类型',
      align: 'center',
      width: 100,
      render: row => {
        const configTypeMap = {
          'SKY': '天空',
          'EARTH': '大地',
          'HUMAN': '人类'
        };
        return <NTag type="default">{configTypeMap[row.configType] || row.configType}</NTag>;
      }
    },
    {
      key: 'gender',
      title: '性别',
      align: 'center',
      width: 80,
      render: row => {
        return row.gender === '男' ? '男' : '女';
      }
    },
    {
      key: 'lunar',
      title: '历法',
      align: 'center',
      width: 80,
      render: row => {
        return row.lunar === '1' ? '农历' : '阳历';
      }
    },
    {
      key: 'operate',
      title: $t('common.operate'),
      align: 'center',
      width: 130,
      render: row => (
        <div class="flex-center gap-8px">
          <NButton type="primary" ghost size="small" onClick={() => edit(row.id)}>
            {$t('common.edit')}
          </NButton>
          <NButton type="primary" ghost size="small" onClick={() => handlePaipan(row.id)}>
            排盘
          </NButton>
        </div>
      )
    }
  ]
});

const { drawerVisible, operateType, checkedRowKeys, onBatchDeleted, editingData, handleEdit } = useTableOperate(
  data,
  getData
);
const { hasAuth } = useAuth();

async function handleadd() {
  handleEdit(null);
}

async function handleBatchDelete() {
  const { error } = await fetchBatchDeleteDestiny({ ids: checkedRowKeys.value });
  if (!error) {
    onBatchDeleted();
  }
}

function edit(id: number) {
  handleEdit(id);
}

function handlePaipan(id: number) {
  window.location.href = `/mobile/ziwei/modules?id=${id}`;
}
</script>

<template>
  <div class="min-h-500px flex-col-stretch gap-16px overflow-hidden lt-sm:overflow-auto">
    <DestinySearch v-model:model="searchParams" @reset="resetSearchParams" @search="getData" />
    <NCard :title="'命运管理'" :bordered="false" size="small" class="sm:flex-1-hidden card-wrapper">
      <template #header-extra>
        <TableHeaderOperation
          v-model:columns="columnChecks"
          :disabled-delete="checkedRowKeys.length === 0"
          :loading="loading"
          table-id="destiny"
          @add="handleadd"
          @delete="handleBatchDelete"
          @refresh="getData"
        >
          <template #default><span v-if="!hasAuth('B_Add_Del_Batch-del')"></span></template>
        </TableHeaderOperation>
      </template>
      <NDataTable
        v-model:checked-row-keys="checkedRowKeys"
        :columns="columns"
        :data="data"
        size="small"
        :flex-height="!appStore.isMobile"
        :scroll-x="962"
        :loading="loading"
        remote
        :row-key="row => row.id"
        :pagination="mobilePagination"
        class="sm:h-full"
      />
      <DestinyOperateDrawer
        v-model:visible="drawerVisible"
        :operate-type="operateType"
        :row-data="editingData"
        @submitted="getData"
      />
    </NCard>
  </div>
</template>

<style scoped></style>