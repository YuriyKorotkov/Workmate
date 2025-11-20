class PerformanceReport:
    def __init__(self, data):
        self.data = data

    def generate(self):
        summary = {}
        for row in self.data:
            position = row['position']
            perf = float(row['performance'])
            if position not in summary:
                summary[position] = []
            summary[position].append(perf)
        # Средняя производительность
        result = []
        for pos, perf_list in summary.items():
            avg_perf = sum(perf_list) / len(perf_list)
            result.append({'position': pos, 'avg_performance': round(avg_perf, 2)})
        # Сортировка
        result.sort(key=lambda x: x['avg_performance'], reverse=True)
        return result
