import json
import re
from pathlib import Path
from collections import Counter

def test_report_content():
    report_path = Path("/app/report.json")
    assert report_path.exists(), "no report.json found"
    
    with open(report_path) as f:
        data = json.load(f)
        
    # Standard schema checks
    assert "total_requests" in data, "Missing 'total_requests'"
    assert "unique_ips" in data, "Missing 'unique_ips'"
    assert "top_path" in data, "Missing 'top_path'"
    
    # Calculate the ground truth locally inside the test container
    paths, ips, total = Counter(), set(), 0
    with open("/app/access.log") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            total += 1
            parts = line.split()
            if parts:
                ips.add(parts[0])
            m = re.search(r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) ', line)
            if m:
                paths[m.group(1)] += 1
                
    expected_top_path = paths.most_common(1)[0][0]
    
    # Assert real outcomes
    assert data["total_requests"] == total, f"Expected total_requests={total}, got {data['total_requests']}"
    assert data["unique_ips"] == len(ips), f"Expected unique_ips={len(ips)}, got {data['unique_ips']}"
    assert data["top_path"] == expected_top_path, f"Expected top_path='{expected_top_path}', got '{data['top_path']}'"