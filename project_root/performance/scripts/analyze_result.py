import csv
import statistics
import sys
from typing import List

# =========================
# SLA 기준 (여기만 바꾸면 됨)
# =========================
AVG_RESPONSE_MS_LIMIT = 2000
P95_RESPONSE_MS_LIMIT = 3000
ERROR_RATE_LIMIT = 1.0  # %
EMPTY_LIST_RATE_LIMIT = 1.0  # % (비어있는 응답 허용 비율)


def load_jtl(file_path: str):
    elapsed_times = []
    success_flags = []
    empty_list_flags = []

    with open(file_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            elapsed_times.append(int(row["elapsed"]))
            success_flags.append(row["success"] == "true")

            # JMeter Response Data에 리스트 JSON 있다고 가정
            response = row.get("responseMessage", "") or row.get("responseData", "")
            empty_list_flags.append(is_empty_list_response(response))

    return elapsed_times, success_flags, empty_list_flags


def is_empty_list_response(response: str) -> bool:
    """
    리스트 조회 API에서
    [] 또는 {"items": []} 같은 응답 탐지
    """
    response = response.strip()
    return response in ("[]", '{"items":[]}', '{"items": []}')


def calc_p95(values: list[int]) -> float:
    values_sorted = sorted(values)
    index = int(len(values_sorted) * 0.95) - 1
    return values_sorted[max(index, 0)]


def analyze(file_path: str):
    elapsed, success, empty_list = load_jtl(file_path)

    total = len(elapsed)
    errors = success.count(False)
    empty_count = empty_list.count(True)

    avg = statistics.mean(elapsed)
    p95 = calc_p95(elapsed)
    error_rate = (errors / total) * 100
    empty_rate = (empty_count / total) * 100

    print("\n====== Performance Test Result ======")
    print(f"Total Requests      : {total}")
    print(f"Average Response(ms): {avg:.2f}")
    print(f"P95 Response(ms)    : {p95}")
    print(f"Error Rate(%)       : {error_rate:.2f}")
    print(f"Empty List Rate(%)  : {empty_rate:.2f}")
    print("====================================\n")

    # =========
    # Assertions (CI Gate)
    # =========
    assert avg < AVG_RESPONSE_MS_LIMIT, f"❌ 평균 응답시간 초과: {avg:.2f}ms"
    assert p95 < P95_RESPONSE_MS_LIMIT, f"❌ P95 응답시간 초과: {p95}ms"
    assert error_rate < ERROR_RATE_LIMIT, f"❌ 오류율 초과: {error_rate:.2f}%"
    assert empty_rate < EMPTY_LIST_RATE_LIMIT, f"❌ 빈 리스트 응답 비율 초과: {empty_rate:.2f}%"

    print("✅ Performance SLA PASSED")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python analyze_result.py <result.jtl>")
        sys.exit(1)

    try:
        analyze(sys.argv[1])
    except AssertionError as e:
        print(str(e))
        sys.exit(2)
