import requests
import pytest
import time
from collections import Counter
from src.utils.endpoints import Endpoints
from src.clients.request_payload_compute import get_common_metric_params
from tests.api.compute.conftest import wait_for_status

#CT-001
def test_ct001_vm_list_validation(api_client):
    response = api_client.get(Endpoints.VIRTUAL_MACHINE)
    assert response.status_code == 200, f"API 호출 실패: {response.status_code}"

    data = response.json()
    assert isinstance(data, list), "응답 데이터가 리스트(배열) 형식이 아닙니다."

    total_count = len(data)    
    print(f"현재 대시보드에 표시될 전체 VM 개수: {total_count}개")
    assert total_count >= 0, "데이터 개수가 음수일 수 없습니다."

#CT-002
def test_ct002_vm_status_mapping_and_count(api_client):
    response = api_client.get(Endpoints.VIRTUAL_MACHINE)
    assert response.status_code == 200, f"API 호출 실패: {response.status_code}"
    
    vm_list = response.json()    
    status_counts = Counter(vm.get("status") if vm.get("status") is not None else "unallocated" for vm in vm_list)
    
    processed_results = {
        "대기중": status_counts.get("idle", 0),
        "실행중": status_counts.get("allocated", 0),
    }
    
    print("\n" + "="*30)
    print(f"전체 VM 수: {len(vm_list)}개")
    print("-" * 30)
    for ui_label, count in processed_results.items():
        print(f" {ui_label:.<10} : {count}개")
    print("="*30)

    total_sum = sum(processed_results.values())
    assert total_sum == len(vm_list), f"합산 오류: {total_sum} != {len(vm_list)}"

#CT-003 ~ CT-007
@pytest.mark.parametrize("metric_type", ["cpu","nvidia_gpu", "memory", "network", "block_storage"])
def test_ct003_ct007_vm_metrics_common(api_client, metric_type):
    vm_id = "33776e2b-5899-4898-833d-19883932388a"
    url = Endpoints.metric_url(vm_id, metric_type)
    params = get_common_metric_params(minutes_ago=120)

    response = api_client.get(url, params=params)
    assert response.status_code == 200

    data = response.json()
    metric_list = data.get("data") if data.get("data") is not None else data.get("metrics", [])

    print(f"\n📊 [{metric_type.upper()}] 리포트")

    if not metric_list:
        print(f"   ⚠️ 데이터 없음")
        return

    processed_values = []
    latest_time = ""

    for entry in metric_list:
        latest_time = entry.get("created") or entry.get("timestamp")
    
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

    avg_val = sum(processed_values) / len(processed_values)
    max_val = max(processed_values)
        
    unit = {"cpu": "%", "memory": "GiB (Free)", "network": "Kbps", "block_storage": "GB", "nvidia_gpu": "%"}.get(metric_type, "")

    print(f"   • 최근 업데이트: {latest_time}")
    print(f"   • 평균 사용량: {avg_val:.2f} {unit}")
    print(f"   • 최대 사용량: {max_val:.2f} {unit}")
    print(f"   • 데이터 포인트: {len(processed_values)}개 수집됨")


#CT-009
def test_vm_create(api_client, resources_cleanup):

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
    vm_id = response.json()['id']
    ctx['vm_id'] = vm_id
    
    for i in range(12):
        vm_info = api_client.get(f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}").json()
        current_status = vm_info.get('status')
        
        if current_status == 'idle':

            nic_res = api_client.patch(f"{Endpoints.NETWORK_INTERFACE}/{ctx['nic_id']}", 
                                    json={"attached_machine_id": vm_id})
            if nic_res.status_code in [200, 204]:
                nic_attached = True
                print("✅ NIC 연결 성공")

            subnet_res = api_client.patch(f"{Endpoints.SUBNET}/{ctx['subnet_id']}", 
                                    json={"attached_machine_id": vm_id})
            if subnet_res.status_code in [200, 204]:
                subnet_attached = True
                print("✅ 서브넷 연결 성공")

            storage_url = f"{Endpoints.BLOCK_STORAGE}/{ctx['storage_id']}"
            storage_res = api_client.patch(storage_url, json={"attached_machine_id": vm_id})
            if storage_res.status_code in [200, 204]:
                storage_attached = True
                print("✅ 블록 스토리지 연결 성공")
            
            if nic_attached and subnet_attached and storage_attached:
                break
        
        time.sleep(5)

    if not (nic_attached and subnet_attached and storage_attached):
        missing = []
        if not nic_attached: missing.append("NIC")
        if not subnet_attached: missing.append("Subnet")
        if not storage_attached: missing.append("Storage")
        print(f"❌ 일부 리소스 연결 실패: {', '.join(missing)}")

#CT-010
def test_get_vm_detail_validation(api_client,resources_cleanup):
    vm_id = resources_cleanup.get('vm_id')
    url = f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}"

    response = api_client.get(url)
    assert response.status_code == 200, f"상세 조회 실패: {response.status_code} - {response.text}"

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
        assert field in res_data, f"❌ 필수 필드 누락: {field}"
        
        assert isinstance(res_data[field], expected_type), \
            f"❌ 필드 '{field}' 타입 불일치 (기대: {expected_type}, 실제: {type(res_data[field])})"
        
        print(f"✅ {field.ljust(15)}: {res_data[field]} ({expected_type.__name__})")

    assert res_data["id"] == vm_id, "❌ 요청한 VM ID와 응답 ID가 다릅니다."
    assert res_data["username"] == "team03", f"❌ 예상치 못한 username: {res_data['username']}"

#CT-011,CT-012
def test_vm_start(api_client, resources_cleanup):
    vm_id = resources_cleanup.get('vm_id')
    zone_uuid = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    payload = {
        "machine_id": vm_id,
        "zone_id": zone_uuid,
        "count": 1
    }
    api_client.post(Endpoints.VM_ALLOCATION, json=payload)
    detail_url = f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}"

    wait_for_status(api_client, detail_url, "allocated")
    print(f"✅ 가상머신 실행 상태 확인 완료")

#CT-013,CT-014
def test_vm_stop(api_client, resources_cleanup):
    vm_id = resources_cleanup.get('vm_id')
    
    alloc_res = api_client.get(Endpoints.VM_ALLOCATION)
    alloc_list = alloc_res.json()
    
    actual_alloc_id = None
    for alloc in alloc_list:
        if alloc.get('machine_id') == vm_id:
            actual_alloc_id = alloc.get('id')
            break
            
    assert actual_alloc_id is not None, f"VM {vm_id}에 매칭되는 Allocation ID를 찾을 수 없습니다."

    stop_url = f"{Endpoints.VM_ALLOCATION}/{actual_alloc_id}"
    print(f"🛑 중지 요청 전송: {stop_url}")
    
    response = api_client.delete(stop_url)
    assert response.status_code in [200, 202, 204]

    detail_url = f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}"
    wait_for_status(api_client, detail_url, "idle")
    print(f"✅ 가상머신 중지 완료 (idle 상태)")

#CT-015
def test_vm_update_name(api_client, resources_cleanup):
    vm_id = resources_cleanup.get('vm_id')
    vm_url = f"{Endpoints.VIRTUAL_MACHINE}/{vm_id}"
    new_name = "vm-team03-updated"

    payload = {"name": new_name}
    response = api_client.patch(vm_url, json=payload)
    
    assert response.status_code in [200, 204], f"이름 수정 실패: {response.text}"

    updated_info = api_client.get(vm_url).json()
    data = updated_info[0] if isinstance(updated_info, list) else updated_info
    
    actual_name = data.get('name')
    print(f"✅ 수정 후 이름 확인: {actual_name}")
    
    assert actual_name == new_name, f"이름이 수정되지 않았습니다. (기대: {new_name}, 실제: {actual_name})"

#CT-017~CT-018
def test_cluster_create(api_client, cluster_cleanup):
    zone_id = "0a89d6fa-8588-4994-a6d6-a7c3dc5d5ad0"
    payload = {
            "name": "cluster-team3-test",
            "zone_id": zone_id,
            "instance_type_id": "ebd06725-a089-4cf8-a0d1-cc7f50b94d17"
        }
    response = api_client.post(Endpoints.CLUSTER, json=payload)
    assert response.status_code in [200, 201], f"생성 실패: {response.text}"

    cluster_id = response.json().get('id')
    cluster_cleanup['cluster_id'] = cluster_id
    print(f"\n🚀 클러스터 생성 요청 성공 (ID: {cluster_id})")

    detail_url = f"{Endpoints.CLUSTER}/{cluster_id}"
    wait_for_status(api_client, detail_url, "idle")
    print(f"✅ 클러스터 상태 'idle' 확인 완료")

#CT-019~CT-021
def test_cluster_list_validation(api_client, cluster_cleanup):
    target_id = cluster_cleanup.get('cluster_id')
    assert target_id is not None

    params = {
        "count": 100
    }
    response = api_client.get(Endpoints.CLUSTER, params=params)
    assert response.status_code == 200

    cluster_list = response.json()
    assert isinstance(cluster_list, list)
    print(f"📋 현재 클러스터 개수: {len(cluster_list)}개")

    my_cluster = next((c for c in cluster_list if c['id'] == target_id), None)
    assert my_cluster is not None
    assert my_cluster['name'] == "cluster-team3-test", f"이름 불일치: {my_cluster['name']}"
    assert my_cluster['instance_type_id'] == "ebd06725-a089-4cf8-a0d1-cc7f50b94d17"
    assert my_cluster['status'] in ["idle", "allocating", "allocated"], f"비정상 상태: {my_cluster['status']}"

    print(f"✅ 이름 확인: {my_cluster['name']}")
    print(f"✅ 인스턴스 타입 확인: {my_cluster['instance_type_id']}")
    print(f"✅ 현재 상태 확인: {my_cluster['status']}")

#CT-022
def test_get_cluster_detail(api_client, cluster_cleanup):
    cluster_id = cluster_cleanup.get('cluster_id')
    if not cluster_id:
        pytest.skip("생성된 클러스터 ID가 없어 상세 조회를 건너뜁니다.")

    url = f"{Endpoints.CLUSTER}/{cluster_id}"
    response = api_client.get(url)
    assert response.status_code == 200
        
    res_data = response.json()
    data = res_data[0] if isinstance(res_data, list) else res_data
        
    assert data['id'] == cluster_id
    assert data['name'] == "cluster-team3-test"
    assert 'status' in data
    print(f"✅ 클러스터 상세 정보 검증 완료 (Status: {data['status']})")

def test_cluster_update_name(api_client, cluster_cleanup):
    cluster_id = cluster_cleanup.get('cluster_id')
    assert cluster_id is not None

    cluster_url = f"{Endpoints.CLUSTER}/{cluster_id}"
    new_cluster_name = "cluster-team3-updated-name"

    payload = {"name": new_cluster_name}
    response = api_client.patch(cluster_url, json=payload)

    assert response.status_code in [200, 204], f"클러스터 이름 수정 실패: {response.text}"

    params = {"count": 100}
    list_response = api_client.get(Endpoints.CLUSTER, params=params)
    assert list_response.status_code == 200
    
    cluster_list = list_response.json()
    my_cluster = next((c for c in cluster_list if c['id'] == cluster_id), None)
    assert my_cluster is not None, f"목록에서 내 클러스터(ID: {cluster_id})를 찾을 수 없습니다."
    
    actual_name = my_cluster.get('name')
    print(f"✅ 목록 내 내 클러스터 이름 확인: {actual_name}")
    
    assert actual_name == new_cluster_name, f"이름 수정 미반영 (기대: {new_cluster_name}, 실제: {actual_name})"