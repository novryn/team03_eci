import pytest
import time
import logging
from src.utils.endpoints import Endpoints
from config import ZONE_ID

logger = logging.getLogger(__name__)


@pytest.fixture(scope="function")
def object_storage_factory(api_client, worker_id="master"):
    """오브젝트 스토리지 리소스 생성 및 자동 정리 팩토리"""
    created = {"buckets": [], "users": [], "grants": []}
    endpoint = Endpoints.OBJECT_STORAGE

    def create_bucket(name_suffix):
        try:
            unique_id = f"{worker_id}-{int(time.time())}"
            bucket_name = f"test-bucket-{name_suffix}-{unique_id}"

            payload = {
                "name": bucket_name,
                "zone_id": ZONE_ID,
                "size_gib": 10,
                "tags": {},
            }

            logger.info(f"Creating bucket: {bucket_name}")
            response = api_client.post(endpoint, json=payload)
            logger.info(f"Create bucket response: {response.status_code}")

            if response.status_code != 200:
                logger.error(
                    f"Bucket creation failed: {response.status_code} - {response.text[:200]}"
                )
                return None

            bucket_id = response.json()["id"]
            created["buckets"].append(bucket_id)

            # 버킷 활성화 대기 (최대 30초)
            logger.info(f"Waiting for bucket {bucket_id} to be activated...")
            for i in range(30):
                check_response = api_client.get(f"{endpoint}/{bucket_id}")
                if check_response.status_code == 200:
                    bucket_data = check_response.json()
                    status = bucket_data.get("status")
                    logger.debug(f"Bucket status: {status} (attempt {i + 1})")

                    if status == "activated":
                        logger.info(f"Bucket {bucket_id} activated successfully")
                        return bucket_id

                time.sleep(1)

            status = bucket_data.get("status")
            message = f"Bucket {bucket_id} not activated after 30 seconds, status: {status}"
            logger.warning(message)
            return bucket_id

        except Exception as e:
            logger.error(f"Exception during bucket creation: {e}", exc_info=True)
            raise

    def create_user(name_suffix):
        try:
            unique_id = f"{worker_id}-{int(time.time())}"
            user_name = f"test-user-{name_suffix}-{unique_id}"

            payload = {
                "zone_id": ZONE_ID,
                "name": user_name,
                "tags": {},
            }

            logger.info(f"Creating user: {user_name}")
            response = api_client.post(f"{endpoint}/user", json=payload)
            logger.info(f"Create user response: {response.status_code}")

            if response.status_code != 200:
                logger.error(
                    f"User creation failed: {response.status_code} - {response.text[:200]}"
                )
                return None

            user_id = response.json()["id"]
            created["users"].append(user_id)

            # 사용자 활성화 대기 (최대 30초)
            logger.info(f"Waiting for user {user_id} to be activated...")
            for i in range(30):
                check_response = api_client.get(f"{endpoint}/user/{user_id}")
                if check_response.status_code == 200:
                    user_data = check_response.json()
                    status = user_data.get("status")
                    logger.debug(f"User status: {status} (attempt {i + 1})")

                    if status == "activated":
                        logger.info(f"User {user_id} activated successfully")
                        return user_id

                time.sleep(1)

            logger.warning(
                f"User {user_id} not activated after 30 seconds, status: {user_data.get('status')}"
            )
            return user_id

        except Exception as e:
            logger.error(f"Exception during user creation: {e}", exc_info=True)
            raise

    def create_grant(bucket_id, user_id):
        try:
            if not bucket_id or not user_id:
                logger.error(
                    f"bucket_id or user_id is None! bucket_id={bucket_id}, user_id={user_id}"
                )
                return None

            payload = {
                "object_storage_id": bucket_id,
                "permission": "read_write",
                "object_storage_user_id": user_id,
                "zone_id": ZONE_ID,
            }

            logger.info(f"Creating grant for bucket {bucket_id} and user {user_id}")
            response = api_client.post(f"{endpoint}/user_grant", json=payload)

            # 200 또는 201 모두 성공으로 처리
            if response.status_code in [200, 201]:
                grant_id = response.json().get("id")
                if grant_id:
                    created["grants"].append(grant_id)

                    # 권한 활성화 대기 (최대 30초)
                    logger.info(f"Waiting for grant {grant_id} to be activated...")
                    for i in range(30):
                        check_response = api_client.get(f"{endpoint}/user_grant/{grant_id}")
                        if check_response.status_code == 200:
                            grant_data = check_response.json()
                            status = grant_data.get("status")
                            logger.debug(f"Grant status: {status} (attempt {i + 1})")

                            if status == "activated":
                                logger.info(f"Grant {grant_id} activated successfully")
                                return grant_id

                        time.sleep(1)

                    logger.warning(f"Grant {grant_id} not activated after 30 seconds")
                    return grant_id
                else:
                    logger.error(f"Grant creation returned no id: {response.text[:200]}")
                    return None
            else:
                logger.error(
                    f"Grant creation failed: {response.status_code} - {response.text[:200]}"
                )
                return None

        except Exception as e:
            logger.error(f"Exception during grant creation: {e}", exc_info=True)
            raise

    # 테스트에 팩토리 제공
    factory = {
        "create_bucket": create_bucket,
        "create_user": create_user,
        "create_grant": create_grant,
    }

    yield factory

    # 테스트 후 자동 정리 (역순으로)
    # 1. 권한 먼저 삭제
    deleted_grants_count = 0
    for grant_id in created["grants"]:
        try:
            logger.info(f"Deleting grant: {grant_id}")
            delete_response = api_client.delete(f"{endpoint}/user_grant/{grant_id}")

            # 409 에러면 리소스가 아직 사용 중 - 재시도
            if delete_response.status_code == 409:
                for retry in range(2):  # 최대 2번 재시도
                    logger.warning(
                        f"Grant {grant_id} still in use, retrying (attempt {retry + 1}/2)..."
                    )
                    time.sleep(3)
                    delete_response = api_client.delete(f"{endpoint}/user_grant/{grant_id}")
                    if delete_response.status_code != 409:
                        break

            # 삭제 완료 대기 (최대 30초)
            for i in range(30):
                check_response = api_client.get(f"{endpoint}/user_grant/{grant_id}")
                if check_response.status_code == 404:
                    logger.info(f"Grant {grant_id} deleted successfully")
                    deleted_grants_count += 1
                    break
                time.sleep(1)
            else:
                logger.error(f"❌ Grant {grant_id} deletion timeout - REMAINS IN SYSTEM")

        except Exception as e:
            logger.error(f"Failed to delete grant {grant_id}: {e}")

    # Grant가 실제로 삭제됐을 때만 추가 대기
    if deleted_grants_count > 0:
        logger.info(f"Waiting 3s for {deleted_grants_count} grants to be fully deleted...")
        time.sleep(3)

    # 2. 버킷 삭제
    for bucket_id in created["buckets"]:
        try:
            logger.info(f"Deleting bucket: {bucket_id}")
            delete_response = api_client.delete(f"{endpoint}/{bucket_id}")

            # 409 에러면 grant가 남아있는 것 - 재시도
            if delete_response.status_code == 409:
                for retry in range(2):  # 최대 2번 재시도
                    logger.warning(
                        f"Bucket {bucket_id} has remaining grants, retrying (attempt {retry + 1}/2)"
                    )
                    time.sleep(3)
                    delete_response = api_client.delete(f"{endpoint}/{bucket_id}")
                    if delete_response.status_code != 409:
                        break

            # 삭제 완료 대기 (최대 30초)
            for i in range(30):
                check_response = api_client.get(f"{endpoint}/{bucket_id}")
                if check_response.status_code == 404:
                    logger.info(f"Bucket {bucket_id} deleted successfully")
                    break
                time.sleep(1)
            else:
                logger.error(f"❌ Bucket {bucket_id} deletion timeout - REMAINS IN SYSTEM")

        except Exception as e:
            logger.error(f"Failed to delete bucket {bucket_id}: {e}")

    # 3. 사용자 삭제
    for user_id in created["users"]:
        try:
            logger.info(f"Deleting user: {user_id}")
            delete_response = api_client.delete(f"{endpoint}/user/{user_id}")

            # 409 에러면 grant가 남아있는 것 - 재시도
            if delete_response.status_code == 409:
                for retry in range(2):  # 최대 2번 재시도
                    logger.warning(
                        f"User {user_id} has remaining grants, retrying (attempt {retry + 1}/2)..."
                    )
                    time.sleep(3)
                    delete_response = api_client.delete(f"{endpoint}/user/{user_id}")
                    if delete_response.status_code != 409:
                        break

            # 삭제 완료 대기 (최대 30초)
            for i in range(30):
                check_response = api_client.get(f"{endpoint}/user/{user_id}")
                if check_response.status_code == 404:
                    logger.info(f"User {user_id} deleted successfully")
                    break
                time.sleep(1)
            else:
                logger.error(f"❌ User {user_id} deletion timeout - REMAINS IN SYSTEM")

        except Exception as e:
            logger.error(f"Failed to delete user {user_id}: {e}")
