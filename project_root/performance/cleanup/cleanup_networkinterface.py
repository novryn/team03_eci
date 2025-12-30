from src.utils.endpoints import Endpoints

##동적 리소스 정리를 위해 외부 cleanup 방식도 검토했으나/
## 팀 합의에 따라 JMeter tearDown + Groovy 기반 정리 방식을 채택


def cleanup_team03_nics(api_client, prefix="nic-team03-"):
    res = api_client.get("/api/user/resource/network/network_interface")
    assert res.status_code == 200

    for nic in res.json():
        name = nic.get("name", "")
        nic_id = nic.get("id")

        if not name.startswith(prefix):
            continue

        try:
            api_client.delete(f"{Endpoints.NETWORK_INTERFACE}/{nic_id}")
        except Exception:
            pass
