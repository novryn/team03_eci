import csv
import sys
from statistics import mean

from src.utils.endpoints import Endpoints

ERROR_RATE_THRESHOLD = 0.01
AVG_MS_THRESHOLD = 1000
P95_MS_THRESHOLD = 2000
MAX_MS_THRESHOLD = 3000
TPS_THRESHOLD = 45


def percentile(values, percent):
    if not values:
        return 0
    values = sorted(values)
    k = (len(values) - 1) * (percent / 100)
    f = int(k)
    c = min(f + 1, len(values) - 1)
    if f == c:
        return values[int(k)]
    return values[f] + (values[c] - values[f]) * (k - f)


def verify_jtl(jtl_path: str) -> None:
    elapsed_times = []
    timestamps = []
    total = 0
    failed = 0

    with open(jtl_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += 1

            success = row["success"].lower() == "true"
            if not success:
                failed += 1

            elapsed_times.append(int(row["elapsed"]))
            timestamps.append(int(row["timeStamp"]))

    if total == 0:
        raise AssertionError("JTL file is empty")

    error_rate = failed / total
    avg = mean(elapsed_times)
    p95 = percentile(elapsed_times, 95)
    max_v = max(elapsed_times)

    duration_sec = (max(timestamps) - min(timestamps)) / 1000
    tps = total / duration_sec if duration_sec > 0 else 0

    assert error_rate < ERROR_RATE_THRESHOLD, f"Error rate too high: {error_rate:.4f}"
    assert avg < AVG_MS_THRESHOLD, f"Average response time too high: {avg:.2f}ms"
    assert p95 < P95_MS_THRESHOLD, f"P95 too high: {p95:.2f}ms"
    assert max_v < MAX_MS_THRESHOLD, f"Max response time too high: {max_v:.2f}ms"
    assert tps >= TPS_THRESHOLD, f"TPS too low: {tps:.2f}"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(2)

    try:
        verify_jtl(sys.argv[1])
        sys.exit(0)
    except AssertionError:
        sys.exit(1)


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
