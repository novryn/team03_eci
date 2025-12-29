class Endpoints:    
    BASE_URL = "https://portal.gov.elice.cloud/api"
    AUTH_CURRENT = f"{BASE_URL}/user/user/auth/current"

    #가상머신
    VIRTUAL_MACHINE = f"{BASE_URL}/user/resource/compute/virtual_machine"
    METRIC = f"{BASE_URL}/user/metric/virtual_machine"
    CLUSTER = f"{BASE_URL}//user/resource/compute/virtual_cluster"   
    @staticmethod
    def metric_url(vm_id, metric_type):
        return f"{Endpoints.METRIC}/{vm_id}/{metric_type}"
    
    #네트워크
    NETWORK_INTERFACE = f"{BASE_URL}/user/resource/network/network_interface"
    SUBNET = f"{BASE_URL}/user/resource/network/subnet"
    PUBLIC_IP = f"{BASE_URL}/user/resource/network/public_ip"
    VIRTUAL_NETWORK = f"{BASE_URL}/user/resource/network/virtual_network"
    
    #스토리지
    OBJECT_STORAGE = f"{BASE_URL}/user/resource/storage/object_storage"
    BLOCK_STORAGE= f"{BASE_URL}/user/resource/storage/block_storage"
    SNAPSHOT = f"{BASE_URL}/user/resource/storage/block_storage/snapshot"
    SCHEDULER = f"{BASE_URL}/user/resource/storage/block_storage/snapshot_scheduler"
    
    #인프라
    REGION = f"{BASE_URL}/user/region"
    ZONE = f"{BASE_URL}/user/infra/zone"
    INSTANCE_TYPE = f"{BASE_URL}/user/infra/instance_type"
    BLOCK_STORAGE_IMAGE = f"{BASE_URL}/user/infra/block_storage_image"
    
    #홈
    RESOURCE_USAGE = f"{BASE_URL}/user/organization/resource_usage"
    VM_ALLOCATION = f"{BASE_URL}/user/resource/compute/virtual_machine_allocation"
    NOTICE = f"{BASE_URL}/user/notice"

    #병렬파일시스템
    PARALLEL_FILE_SYSTEM = f"{BASE_URL}/user/resource/storage/parallel_file_system"

