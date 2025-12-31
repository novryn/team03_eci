import subprocess
import os
from datetime import datetime
import shutil
import sys
from dotenv import load_dotenv

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_PATH)

# 1️⃣ 경로 설정
JMETER_CMD = "jmeter"  # PATH에 jmeter 추가되어 있어야 함
TEST_PLAN = r"project_root\performance\blk_test.jmx"  # GET 요청용 JMeter .jmx 파일
RESULT_DIR = r"project_root\performance"                  # 결과 저장 폴더

# 결과 폴더 생성
os.makedirs(RESULT_DIR, exist_ok=True)

# 타임스탬프 붙여서 파일 이름 생성
timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
RESULT_FILE = os.path.join(RESULT_DIR, f"result_{timestamp}.jtl")
LOG_FILE = os.path.join(RESULT_DIR, f"jmeter_{timestamp}.log")
REPORT_DIR = os.path.join(RESULT_DIR, f"report_{timestamp}")


# 2️⃣ JMeter 테스트 실행 (non-GUI)
cmd_run = [
    JMETER_CMD,
    "-n",                    # non-GUI 모드
    "-t", TEST_PLAN,         # 테스트 플랜 파일
    "-l", RESULT_FILE,       # 결과 JTL 저장
    "-j", LOG_FILE,          # jmeter.log 저장
    "-e",                    # HTML 리포트 생성
    "-o", REPORT_DIR,        # HTML 리포트 출력 경로
    f"-JACCESS_TOKEN={ACCESS_TOKEN}",  # 🔑 Authorization 토큰
]


print("🔹 JMeter 테스트 실행 시작...")
try:
    subprocess.run(cmd_run, check=True, timeout=300, shell=True)
except subprocess.TimeoutExpired:
    print("⚠️ JMeter 테스트가 timeout 되었습니다. (300초)")
    sys.exit(1)
except subprocess.CalledProcessError as e:
    print("⚠️ JMeter 실행 중 오류 발생!")
    print(e)
    sys.exit(1)

# 3️⃣ HTML 리포트 생성
if os.path.exists(REPORT_DIR):
    shutil.rmtree(REPORT_DIR)

cmd_report = [
    JMETER_CMD,
    "-g", RESULT_FILE,  # 기존 JTL 파일
    "-o", REPORT_DIR    # HTML 리포트 생성 경로 (비어 있어야 함)
]

print("🔹 HTML 리포트 생성 시작...")
try:
    subprocess.run(cmd_report, check=True, shell=True)
    print(f"✅ HTML 리포트 생성 완료! {REPORT_DIR}\\index.html")
except subprocess.CalledProcessError:
    print("⚠️ HTML 리포트 생성 실패. JTL 파일 확인 필요")
    sys.exit(1)

# 4️⃣ 완료 안내
print("🔹 모든 작업 완료!")
print(f"결과 JTL 파일: {RESULT_FILE}")
print(f"로그 파일: {LOG_FILE}")
print(f"HTML 리포트: {REPORT_DIR}\\index.html")


# 5️⃣ JTL 검증 (assert)
# print("🔹 JTL 파일 검증 시작...")
# try:
#     with open(RESULT_FILE, "r", encoding="utf-8") as f:
#         reader = csv.DictReader(f)
#         failed_samples = [row for row in reader if row.get("success") != "true"]

#     if failed_samples:
#         print(f"⚠️ {len(failed_samples)}개의 샘플이 실패했습니다!")
#         # 필요하면 상세 내용도 출력
#         for row in failed_samples[:5]:  # 최대 5개만 출력
#             print(f"샘플: {row.get('label')}, 코드: {row.get('responseCode')}, 메시지: {row.get('responseMessage')}")
#         # 테스트 실패로 처리
#         sys.exit(1)
#     else:
#         print("✅ 모든 샘플 성공!")

# except FileNotFoundError:
#     print("⚠️ JTL 파일을 찾을 수 없습니다. 테스트 실패")
#     sys.exit(1)