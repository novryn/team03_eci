from datetime import datetime, UTC, timedelta

def get_common_metric_params(minutes_ago=60):

    now = datetime.now(UTC)
    past = now - timedelta(minutes=minutes_ago)
    
    return {
        "created_min": past.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "created_max": now.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "created_min_op": "ge",
        "created_max_op": "le",
        "agg": "avg",
        "agg_time_window": 3600
    }
