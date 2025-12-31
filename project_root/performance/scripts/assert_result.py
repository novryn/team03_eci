import sys
import pandas as pd
import numpy as np

# 검증 기준
CRITERIA = {
    "error_rate": 0.01,
    "p95": 2000,
    "avg": 1000,
    "max": 3000,
    "tps": 45
}

def main(jtl_file):
    df = pd.read_csv(jtl_file)

    # GET 요청만 필터링
    df_get = df[df['label'].str.contains("block_get", case=False, na=False)]

    total_requests = len(df_get)
    if total_requests == 0:
        print("GET 요청이 없습니다.")
        sys.exit(1)

    # ✅ 전체 테스트 시간 (Test Plan 전체 기준)
    start_ts = df['timeStamp'].min()
    end_ts = df['timeStamp'].max()
    total_time_sec = (end_ts - start_ts) / 1000

    if total_time_sec <= 0:
        print("테스트 시간 계산 오류")
        sys.exit(1)

    # 에러율
    failed_requests = df_get[df_get['success'] == False].shape[0]
    error_rate = failed_requests / total_requests

    # 응답 시간 지표
    elapsed = df_get['elapsed']
    avg = elapsed.mean()
    p95 = np.percentile(elapsed, 95)
    max_val = elapsed.max()

    # ✅ TPS (전체 테스트 시간 기준)
    tps = total_requests / total_time_sec

    # 결과 출력
    print("\n========== Performance Result ==========")
    print("API              : block_get")
    print(f"Total Time       : {total_time_sec:.2f} sec (Test Plan)")
    print(f"Total Requests   : {total_requests}")
    print(f"TPS              : {tps:.2f}")
    print(f"Error Rate       : {error_rate * 100:.2f} %")
    print(f"Avg Response     : {avg:.0f} ms")
    print(f"P95 Response     : {p95:.0f} ms")
    print(f"Max Response     : {max_val:.0f} ms")
    print("========================================\n")

    # 검증
    assert error_rate < CRITERIA['error_rate'], \
        f"Error Rate too high: {error_rate:.2%}"

    assert avg < CRITERIA['avg'], \
        f"Avg response time too high: {avg:.0f}ms"

    assert p95 < CRITERIA['p95'], \
        f"P95 response time too high: {p95:.0f}ms"

    assert max_val < CRITERIA['max'], \
        f"Max response time too high: {max_val:.0f}ms"

    assert tps >= CRITERIA['tps'] * 0.95, \
        f"TPS too low: {tps:.2f}"

    print("GET 요청 검증 성공 ✅")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python analyze_result.py <jtl_file>")
        sys.exit(1)

    jtl_file = sys.argv[1]
    main(jtl_file)
