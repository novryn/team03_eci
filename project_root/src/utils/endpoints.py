class Endpoints:    
    BASE_URL = "https://portal.gov.elice.cloud/api"
    AUTH_CURRENT = f"{BASE_URL}/user/user/auth/current"  
    NETWORK_INTERFACE = f"{BASE_URL}/user/resource/network/network_interface"  
    VIRTUAL_MACHINE = f"{BASE_URL}/user/resource/compute/virtual_machine"
    METRIC = f"{BASE_URL}/user/metric/virtual_machine"
       
    @staticmethod
    def metric_url(vm_id, metric_type):
        return f"{Endpoints.METRIC}/{vm_id}/{metric_type}"