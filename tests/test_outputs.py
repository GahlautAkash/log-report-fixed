import json

def load_report():
    with open("/app/report.json") as f:
        return json.load(f)

def test_total_requests():
    """Success Criterion 3: report contains the correct total_requests value."""
    report = load_report()
    assert report["total_requests"] == 6

def test_unique_ips():
    """Verifies success criterion 4."""
    report = load_report()
    assert report["unique_ips"] == 3

def test_top_path():
    """Verifies success criterion 5."""
    report = load_report()
    assert report["top_path"] == "/index.html"