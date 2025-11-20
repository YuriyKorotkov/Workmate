import pytest
from reports.performance import PerformanceReport

sample_data = [
    {'name': 'A', 'position': 'Backend', 'performance': '4.8'},
    {'name': 'B', 'position': 'Backend', 'performance': '4.2'},
    {'name': 'C', 'position': 'Frontend', 'performance': '4.5'},
]

def test_average_performance():
    report = PerformanceReport(sample_data)
    result = report.generate()
    backend_perf = next(r for r in result if r['position'] == 'Backend')
    assert backend_perf['avg_performance'] == 4.5
