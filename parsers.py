mport csv

def parse_log(path):
    entries = []
    malformed = 0
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                date, time, level, service, message = line.split(" ", 4)
                entries.append({"date": date, "time": time, "level": level, "service": service, "message": message})
            except ValueError:
                malformed += 1
    return entries, malformed

def parse_billing(path):
    rows = []
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            row["cost"] = float(row["cost"])
            row["budget"] = float(row["budget"])
            rows.append(row)
    return rows
