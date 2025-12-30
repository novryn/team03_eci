#!/usr/bin/env python3
import sys
import pandas as pd
import numpy as np

# 검증 기준
CRITERIA = {
    "error_rate": 0.01,   # 1%
    "p95": 2000,          # ms
    "avg": 1000,          # ms
    "max": 3000,          # ms
    "tps": 50             # 초당 처리량
}

def main(jtl_file, total_time_sec):
    df = pd.read_csv(jtl_file)

    total_requests = len(df)
    failed_requests = df[df['success'] == False].shape[0]
    error_rate = failed_requests / total_requests

    elapsed = df['elapsed']
    avg = elapsed.mean()
    p95 = np.percentile(elapsed, 95)
    max_val = elapsed.max()

    tps = total_requests / total_time_sec

    # -------------------------
    # assert 문으로 검증
    # -------------------------
    assert error_rate < CRITERIA['error_rate'], f"Error Rate too high: {error_rate:.2%}"
    assert avg < CRITERIA['avg'], f"Avg response time too high: {avg:.0f}ms"
    assert p95 < CRITERIA['p95'], f"P95 response time too high: {p95:.0f}ms"
    assert max_val < CRITERIA['max'], f"Max response time too high: {max_val:.0f}ms"
    assert tps >= CRITERIA['tps'] * 0.95, f"TPS too low: {tps:.2f}"

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python check_perf_assert.py <jtl_file> <total_test_time_sec>")
        sys.exit(1)

    jtl_file = sys.argv[1]
    total_time_sec = float(sys.argv[2])
    main(jtl_file, total_time_sec)
