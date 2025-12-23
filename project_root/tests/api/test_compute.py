import requests
import pytest
from collections import Counter
from src.utils.api_client import api_request

BASE_URL = "https://portal.gov.elice.cloud/api"

def test_compute_vm_list_validation(access_token):
    response = api_request(
        "GET",
        f"{BASE_URL}/user/resource/compute/virtual_machine",
        access_token
    )
    assert response.status_code == 200, f"API 호출 실패: {response.status_code}"

    data = response.json()

    assert isinstance(data, list), "응답 데이터가 리스트(배열) 형식이 아닙니다."

    total_count = len(data)
    
    print(f"\n[검증 결과] 현재 대시보드에 표시될 전체 VM 개수: {total_count}개")

    assert total_count >= 0, "데이터 개수가 음수일 수 없습니다."

def test_vm_status_mapping_and_count(access_token):

    response = api_request(
        "GET",
        f"{BASE_URL}/user/resource/compute/virtual_machine",
        access_token
    )
    assert response.status_code == 200
    
    vm_list = response.json()
    
    status_counts = Counter(vm.get("status") if vm.get("status") is not None else "unallocated" for vm in vm_list)
    
    processed_results = {
        "대기중": status_counts.get("idle", 0),
        "실행중": status_counts.get("allocated", 0),
        "미할당": status_counts.get("unallocated", 0)
    }
    
    print("\n" + "="*30)
    print(f"전체 VM 수: {len(vm_list)}개")
    print("-" * 30)
    for ui_label, count in processed_results.items():
        print(f" {ui_label:.<10} : {count}개")
    print("="*30)

    total_sum = sum(processed_results.values())
    assert total_sum == len(vm_list), f"합산 오류: {total_sum} != {len(vm_list)}"