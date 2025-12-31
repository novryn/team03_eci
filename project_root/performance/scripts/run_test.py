import os
import subprocess
from datetime import datetime

def run_jmeter_test():
    # 1. 프로젝트 기준 경로 설정 (scripts 폴더 내부에서 실행하더라도 root를 찾을 수 있게 설정)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.abspath(os.path.join(current_dir, "../../"))
    
    # 2. 실행 시간 기반 타임스탬프 생성 (결과 파일명 구분용)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    # 3. 주요 경로 정의 (상대 경로 활용)
    jmx_file = os.path.join(project_root, "performance", "jmx", "web_test.jmx") # 미리 저장한 jmx 파일명에 맞추세요.
    result_jtl = os.path.join(project_root, "performance", "result", f"result_{timestamp}.jtl")
    report_dir = os.path.join(project_root, "performance", "report", f"report_{timestamp}")
    
    # 4. 결과 저장 폴더가 없으면 생성
    os.makedirs(os.path.dirname(result_jtl), exist_ok=True)

    # 5. JMeter 명령어 구성
    # -n: CLI 모드, -t: JMX파일, -l: 결과로그파일, -e: 테스트 후 리포트생성, -o: 리포트저장위치
    jmeter_cmd = [
        "jmeter",
        "-n",
        "-t", jmx_file,
        "-l", result_jtl,
        "-e",
        "-o", report_dir
    ]

    print(f"[{datetime.now()}] JMeter 테스트를 시작합니다...")
    print(f"대상 파일: {jmx_file}")

    try:
        # 6. 명령어 실행
        result = subprocess.run(jmeter_cmd, shell=True, check=True)
        if result.returncode == 0:
            print("-" * 50)
            print("테스트가 성공적으로 완료되었습니다!")
            print(f"결과 로그(JTL): {result_jtl}")
            print(f"리포트 폴더: {report_dir}")
            print("-" * 50)
            print(f"💡 브라우저에서 {os.path.join(report_dir, 'index.html')} 파일을 열어 확인하세요.")
    except subprocess.CalledProcessError as e:
        print(f"에러 발생: JMeter 실행 중 문제가 발생했습니다.\n{e}")
    except FileNotFoundError:
        print("에러: 'jmeter' 명령어를 찾을 수 없습니다. 환경 변수(Path) 설정을 확인하세요.")

if __name__ == "__main__":
    run_jmeter_test()