def count_levels(entries):
    result = {}
    for e in entries:
        if e["level"] not in ("ERROR", "WARNING"):
            continue
        service = e["service"]
        if service not in result:
            result[service] = {"ERROR": 0, "WARNING": 0}
        result[service][e["level"]] += 1
    return result

def totals_by_team(rows):
    result = {}
    for r in rows:
        team = r["team"]
        if team not in result:
            result[team] = {"total_cost": 0.0, "total_budget": 0.0}
        result[team]["total_cost"] += r["cost"]
        result[team]["total_budget"] += r["budget"]
    for team in result:
        result[team]["over_budget"] = result[team]["total_cost"] > result[team]["total_budget"]
    return result

def busiest_minute(entries):
    counts = {}
    for e in entries:
        minute = f"{e['date']} {e['time'][:5]}"
        counts[minute] = counts.get(minute, 0) + 1
    if not counts:
        return None, 0
    minute = max(counts, key=counts.get)
    return minute, counts[minute]
