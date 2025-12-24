class Endpoints:
    BASE_URL = "https://portal.gov.elice.cloud/api"
    AUTH_CURRENT = f"{BASE_URL}/user/user/auth/current"
    VIRTUAL_MACHINE = f"{BASE_URL}/user/resource/compute/virtual_machine"

    NETWORK_INTERFACE = f"{BASE_URL}/user/resource/network/network_interface"
    SUBNET = f"{BASE_URL}/user/resource/network/subnet"
    PUBLIC_IP = f"{BASE_URL}/user/resource/network/public_ip"
    VIRTUAL_NETWORK = f"{BASE_URL}/user/resource/network/virtual_network"
    NETWORK_INTERFACE = f"{BASE_URL}/user/resource/network/network_interface"
    BLOCK_STORAGE= f"{BASE_URL}/user/resource/storage/block_storage"
    SNAPSHOT = f"{BASE_URL}/user/resource/storage/block_storage/snapshot"
