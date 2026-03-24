"""Focus: Real-time alert deduplication, common in Verkada’s fault-detection systems. Problem: Deduplicate Alerts (Custom, Medium) A camera system generates alerts with timestamps and types (e.g., “motion”, “tamper”). Alerts are considered duplicates if they have the same type and occur within d seconds of each other. Given an array of alerts alerts where alerts[i] = [timestamp_i, type_i] and an integer d, return a deduplicated array keeping the earliest alert for each group of duplicates. Sort output by timestamp ascending. 

Example: Input: alerts = [[1,"motion"],[2,"tamper"],[3,"motion"],[5,"motion"]], d = 2 Output: [[1,"motion"],[2,"tamper"]] Explanation: • [1,“motion”] and [3,“motion”] are within 2 seconds, keep [1,“motion”]. • [3,“motion”] and [5,“motion”] are not within 2 seconds of [1,“motion”], but [5,“motion”] is deduplicated as it’s later. • [2,“tamper”] is unique."""

def deduplicateAlerts(alerts, d):
    alerts.sort(key=lambda x: x[0])  # sort by timestamp ascending
    last_seen = {}  # {type: last_kept_timestamp}
    result = []

    for ts, alert_type in alerts:
        if alert_type not in last_seen or ts - last_seen[alert_type] > d:
            result.append([ts, alert_type])
            last_seen[alert_type] = ts
        # else: skip (duplicate within d seconds)
    
    return result


alerts = [[1,"motion"],[2,"tamper"],[3,"motion"], [5,"motion"]]
d = 2
print(deduplicateAlerts(alerts, d))


def deduplicateAlerts2(alerts, d):
    alerts.sort(key=lambda x: x[0])  # sort by timestamp ascending
    n = len(alerts)
    used = [False] * n
    result = []
    
    for i in range(len(alerts)):
        if used[i]:
            continue
        
        # This is the earliest alert in a new group
        result.append(alerts[i])
        used[i] = True
        
        current_type = alerts[i][1]
        last_timestamp = alerts[i][0]
        
        # Mark all subsequent alerts of same type within d seconds as duplicates
        for j in range(i + 1, len(alerts)):
            if alerts[j][1] == current_type and not used[j]:
                if alerts[j][0] - last_timestamp <= d:
                    used[j] = True
                    last_timestamp = alerts[j][0]  # Update for transitive chaining
    
    return result

alerts = [[1,"motion"],[2,"tamper"],[3,"motion"], [5,"motion"]]
d = 2
print(deduplicateAlerts2(alerts, d))