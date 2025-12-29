import pytest
import time
from collections import Counter
from src.utils.endpoints import Endpoints
from tests.api.compute.conftest  import wait_for_status, get_common_metric_params


#CT-001
def test_ct_001_vm_list_validation(api_client):
    response = api_client.get(Endpoints.VIRTUAL_MACHINE)
    assert response.status_code == 200, "⛔test_ct001_vm_list_validation - API 호출 실패"

    data = response.json()
    assert isinstance(data, list), "⛔test_ct001_vm_list_validation - 리스트 형식이 아님"

    total_count = len(data)    
    assert total_count >= 0, "⛔test_ct001_vm_list_validation - 데이터 개수 조회 실패"


#CT-002
def test_ct_002_vm_status_mapping_and_count(api_client):
    response = api_client.get(Endpoints.VIRTUAL_MACHINE)
    assert response.status_code == 200, "⛔test_ct002_vm_status_mapping_and_count - API 호출 실패"
    
    vm_list = response.json()    
    status_counts = Counter(vm.get("status") 
                            if vm.get("status") is not None else "unallocated" for vm in vm_list)
    
    processed_results = {
        "대기중": status_counts.get("idle", 0),
        "실행중": status_counts.get("allocated", 0),
    }

    total_sum = sum(processed_results.values())
    assert total_sum == len(vm_list), "⛔test_ct002_vm_status_mapping_and_count - 합계 오류"


#CT-003 ~ CT-007
@pytest.mark.parametrize("metric_type", ["cpu","nvidia_gpu", "memory", "network", "block_storage"])
def test_ct_003_ct_007_vm_metrics_common(api_client, metric_type):
    vm_id = "33776e2b-5899-4898-833d-19883932388a"
    url = Endpoints.metric_url(vm_id, metric_type)
    params = get_common_metric_params(minutes_ago=120)

    response = api_client.get(url, params=params)
    assert response.status_code == 200, "⛔test_ct_003_ct_007_vm_metrics_common - API 호출 실패"

    data = response.json()
    metric_list = data.get("data") if data.get("data") is not None else data.get("metrics", [])

    if not metric_list:
        return

    processed_values = []
    for entry in metric_list:
        assert (entry.get("created") or entry.get("timestamp")), \
            "⛔test_ct_003_ct_007_vm_metrics_common - 데이터에 시간 정보가 없음"

        if metric_type == "cpu" and "idle_pct" in entry:
            processed_values.append(100 - entry["idle_pct"])
        elif metric_type == "memory":
            processed_values.append(entry.get("available_kib", 0) / 1024 / 1024)
        elif metric_type == "network":
            processed_values.append(entry.get("rx_bps", 0) / 1000)
        elif metric_type == "block_storage":
            processed_values.append(entry.get("usage_bytes", 0) / 1024 / 1024 / 1024)
        else:
            processed_values.append(entry.get("value", 0))

    assert len(processed_values) > 0, \
        "⛔test_ct_003_ct_007_vm_metrics_common - 데이터가 수집되지 않음"

    avg_val = sum(processed_values) / len(processed_values)
    max_val = max(processed_values)

    assert avg_val >= 0, "⛔test_ct_003_ct_007_vm_metrics_common - 평균값이 음수"
    assert max_val >= 0, "⛔test_ct_003_ct_007_vm_metrics_common - 최대값이 음수"


#CT-009
def test_ct_009_vm_create(api_client, resources_cleanup):

    ctx = resources_cleanup
    zone_uuid = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    nic_attached = False
    subnet_attached = False
    storage_attached = False    

    vm_payload = {
        "name": "vm-team03",
        "zone_id": zone_uuid,
        "instance_type_id": "830e2041-d477-4058-a65c-386a93ead237",
        "username": "team03",
        "password": "admin1212!@",
        "always_on": False,
        "dr": False,
        "on_init_script": ""
    }
    response = api_client.post(f"{Endpoints.VIRTUAL_MACHINE}", json=vm_payload)
    assert response.status_code == 200, "⛔test_ct_009_ct_007_vm_create - API 호출 실패"

    vm_id = response.json()['id']
    ctx['vm_id'] = vm_id
    
    for _i in range(12):
        vm_info = api_client.get(f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}").json()
        current_status = vm_info.get('status')
        
        if current_status == 'idle':

            nic_res = api_client.patch(f"{Endpoints.NETWORK_INTERFACE}/{ctx['nic_id']}", 
                                    json={"attached_machine_id": vm_id})
            if nic_res.status_code in [200, 204]:
                nic_attached = True

            subnet_res = api_client.patch(f"{Endpoints.SUBNET}/{ctx['subnet_id']}", 
                                    json={"attached_machine_id": vm_id})
            if subnet_res.status_code in [200, 204]:
                subnet_attached = True

            storage_url = f"{Endpoints.BLOCK_STORAGE}/{ctx['storage_id']}"
            storage_res = api_client.patch(storage_url, json={"attached_machine_id": vm_id})
            if storage_res.status_code in [200, 204]:
                storage_attached = True
            
            if nic_attached and subnet_attached and storage_attached:
                break
        
        time.sleep(5)

    all_attached = nic_attached and subnet_attached and storage_attached

    if not all_attached:
        missing = []
        if not nic_attached:
            missing.append("NIC")
        if not subnet_attached: 
            missing.append("Subnet")
        if not storage_attached: 
            missing.append("Storage")
        assert all_attached, "⛔test_ct_009_vm_create - 리소스 연결 실패"


#CT-010
def test_ct_010_get_vm_detail_validation(api_client,resources_cleanup):
    vm_id = resources_cleanup.get('vm_id')
    url = f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}"

    response = api_client.get(url)
    assert response.status_code == 200, "⛔test_ct_010_vm_detail_validation - API 호출 실패"

    res_data = response.json()
    check_list = {
        "id": str,
        "name": str,
        "cpu_vcore": int,
        "memory_gib": int,
        "status": str,
        "always_on": bool,
        "dr": bool,
        "tags": dict,
        "devices": list
    }

    for field, expected_type in check_list.items():
        assert field in res_data, "⛔test_ct_010_vm_detail_validation - 필수 필드 누락"
        
        assert isinstance(res_data[field], expected_type), \
            "⛔test_ct_010_vm_detail_validation - instance 타입 불일치"

    assert res_data["id"] == vm_id, "⛔test_ct_010_vm_detail_validation - id 불일치"
    assert res_data["username"] == "team03", "⛔test_ct_010_vm_detail_validation - username 불일치"


#CT-011,CT-012
def test_ct_011_ct_012_vm_start(api_client, resources_cleanup):
    vm_id = resources_cleanup.get('vm_id')
    assert vm_id is not None, "⛔test_ct_011_ct_012_vm_start - vm id 없음"

    zone_uuid = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    payload = {
        "machine_id": vm_id,
        "zone_id": zone_uuid,
        "count": 1
    }
    response = api_client.post(Endpoints.VM_ALLOCATION, json=payload)
    assert response.status_code in [200, 201, 202], "⛔test_ct_011_ct_012_vm_start - vm 실행 실패"

    detail_url = f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}"
    wait_for_status(api_client, detail_url, "allocated")

    final_info = api_client.get(detail_url).json()
    data = final_info[0] if isinstance(final_info, list) else final_info
    
    actual_status = data.get('status')
    assert actual_status == "allocated", "⛔test_ct_011_ct_012_vm_start - vm 상태 불일치"


#CT-013,CT-014
def test_ct_013_ct_014_vm_stop(api_client, resources_cleanup):
    vm_id = resources_cleanup.get('vm_id')
    
    alloc_res = api_client.get(Endpoints.VM_ALLOCATION)
    alloc_list = alloc_res.json()
    
    actual_alloc_id = None
    for alloc in alloc_list:
        if alloc.get('machine_id') == vm_id:
            actual_alloc_id = alloc.get('id')
            break
            
    assert actual_alloc_id is not None, \
        "⛔test_ct_013_ct_014_vm_stop - Allocation ID를 찾을 수 없음"

    stop_url = f"{Endpoints.VM_ALLOCATION}/{actual_alloc_id}"
    
    response = api_client.delete(stop_url)
    assert response.status_code in [200, 202, 204], \
        "⛔test_ct_013_ct_014_vm_stop - 중지 API 호출 실패"

    detail_url = f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}"
    wait_for_status(api_client, detail_url, "idle")


#CT-015
def test_ct_015_vm_update_name(api_client, resources_cleanup):
    vm_id = resources_cleanup.get('vm_id')
    vm_url = f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}"
    new_name = "vm-team03-updated"

    payload = {"name": new_name}
    response = api_client.patch(vm_url, json=payload)
    
    assert response.status_code in [200, 204], "⛔test_ct_015_vm_update_name - 수정 API 호출 실패"

    updated_info = api_client.get(vm_url).json()
    data = updated_info[0] if isinstance(updated_info, list) else updated_info
    
    actual_name = data.get('name')    
    assert actual_name == new_name, "⛔test_ct_015_vm_update_name - 이름 수정 실패"


#CT-017~CT-018
def test_ct_017_ct_018_cluster_create(api_client, cluster_cleanup):
    zone_id = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    payload = {
            "name": "cluster-team3-test",
            "zone_id": zone_id,
            "instance_type_id": "ebd06725-a089-4cf8-a0d1-cc7f50b94d17"
        }
    response = api_client.post(Endpoints.CLUSTER, json=payload)
    assert response.status_code in [200, 201], \
        "⛔test_ct_017_ct_018_cluster_create - 생성 API 호출 실패"

    cluster_id = response.json().get('id')
    cluster_cleanup['cluster_id'] = cluster_id

    detail_url = f"{Endpoints.CLUSTER}/{cluster_id}"
    wait_for_status(api_client, detail_url, "idle")


#CT-019~CT-020
def test_ct_019_ct_020_cluster_list_validation(api_client, cluster_cleanup):
    target_id = cluster_cleanup.get('cluster_id')
    assert target_id is not None, "⛔test_ct_019_ct_020_cluster_list_validation - 클러스터 id 없음"

    params = {
        "count": 100
    }

    response = api_client.get(Endpoints.CLUSTER, params=params)
    assert response.status_code == 200, \
        "⛔test_ct_019_ct_020_cluster_list_validation - API 호출 실패"

    cluster_list = response.json()
    assert isinstance(cluster_list, list), \
        "⛔test_ct_019_ct_020_cluster_list_validation - 클러스터 개수 요청 실패"


    my_cluster = next((c for c in cluster_list if c['id'] == target_id), None)
    assert my_cluster is not None
    assert my_cluster['name'] == "cluster-team3-test", \
         "⛔test_ct_019_ct_020_cluster_list_validation - 이름 불일치"
    assert my_cluster['instance_type_id'] == "ebd06725-a089-4cf8-a0d1-cc7f50b94d17", \
        "⛔test_ct_019_ct_020_cluster_list_validation - instance_type_id 불일치"
    assert my_cluster['status'] in ["idle", "allocating", "allocated"], \
        "⛔test_ct_019_ct_020_cluster_list_validation - 비정상 상태"


#CT-021
def test_ct_021_get_cluster_detail(api_client, cluster_cleanup):
    cluster_id = cluster_cleanup.get('cluster_id')

    url = f"{Endpoints.CLUSTER}/{cluster_id}"
    response = api_client.get(url)
    assert response.status_code == 200, "⛔test_ct_021_get_cluster_detail - API 호출 실패"
        
    res_data = response.json()
    data = res_data[0] if isinstance(res_data, list) else res_data
        
    assert data['id'] == cluster_id, "⛔test_ct_021_get_cluster_detail - id 불일치"
    assert data['name'] == "cluster-team3-test", "⛔test_ct_021_get_cluster_detail - name 불일치"
    assert 'status' in data, "⛔test_ct_021_get_cluster_detail - 'status' 필드 누락"


#CT-022
def test_ct_022_cluster_update_name(api_client, cluster_cleanup):
    cluster_id = cluster_cleanup.get('cluster_id')
    assert cluster_id is not None

    cluster_url = f"{Endpoints.CLUSTER}/{cluster_id}"
    new_cluster_name = "cluster-team3-updated-name"

    payload = {"name": new_cluster_name}
    response = api_client.patch(cluster_url, json=payload)

    assert response.status_code in [200, 204], \
        "⛔test_ct_022_cluster_update_name - 클러스터 이름 수정 실패"

    params = {"count": 100}
    list_response = api_client.get(Endpoints.CLUSTER, params=params)
    assert list_response.status_code == 200, "⛔test_ct_022_cluster_update_name - API 호출 실패"
    
    cluster_list = list_response.json()
    my_cluster = next((c for c in cluster_list if c['id'] == cluster_id), None)
    assert my_cluster is not None, "⛔test_ct_022_cluster_update_name - 목록에서 id 찾을 수 없음"
    
    actual_name = my_cluster.get('name')
    assert actual_name == new_cluster_name, "⛔test_ct_022_cluster_update_name - 이름 수정 실패"