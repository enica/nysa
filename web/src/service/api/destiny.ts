import { request } from '../request';

/** get destiny list */
export function fetchGetDestinyList(data?: Api.Destiny.DestinySearchParams) {
  return request<Api.Destiny.DestinyList>({
    url: '/destiny/all',
    method: 'post',
    data
  });
}

/** get destiny by id */
export function fetchGetDestinyById(id: number) {
  return request<Api.Destiny.Destiny>({
    url: `/destiny/${id}`,
    method: 'get'
  });
}

/** add destiny */
export function fetchCreateDestiny(data?: Api.Destiny.DestinyAddParams) {
  return request<Api.Destiny.DestinyList, 'json'>({
    url: '/destiny/create',
    method: 'post',
    data
  });
}

/** update destiny */
export function fetchUpdateDestiny(data?: Api.Destiny.DestinyUpdateParams) {
  return request<Api.Destiny.DestinyList, 'json'>({
    url: `/destiny/${data?.id}`,
    method: 'patch',
    data
  });
}

/** delete destiny */
export function fetchDeleteDestiny(data?: Api.SystemManage.CommonDeleteParams) {
  return request<Api.Destiny.DestinyList>({
    url: `/destiny/${data?.id}`,
    method: 'delete'
  });
}

/** batch delete destiny */
export function fetchBatchDeleteDestiny(data?: Api.SystemManage.CommonBatchDeleteParams) {
  return request<Api.Destiny.DestinyList>({
    url: '/destiny/batch-delete',
    method: 'delete',
    data
  });
}

/** calculate ziwei chart by id */
export function fetchCalculateZiweiById(id: number) {
  return request({
    url: `/ziwei/calculate?id=${id}`,
    method: 'get'
  });
}
