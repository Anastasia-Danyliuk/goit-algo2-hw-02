from dataclasses import dataclass
from typing import List, Dict


@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:

    jobs = [PrintJob(**job) for job in print_jobs]
    printer_limits = PrinterConstraints(**constraints)

    jobs.sort(key=lambda job: (job.priority, -job.print_time))

    print_order: List[str] = []
    total_time: int = 0
    remaining_jobs: List[PrintJob] = jobs[:]

    while remaining_jobs:
        current_batch: List[PrintJob] = []
        current_volume: float = 0.0
        jobs_to_remove = []

        for job in remaining_jobs:
            volume_ok = (current_volume + job.volume <= printer_limits.max_volume)
            items_ok = (len(current_batch) < printer_limits.max_items)

            if volume_ok and items_ok:
                current_volume += job.volume
                current_batch.append(job)
                jobs_to_remove.append(job)

            if len(current_batch) == printer_limits.max_items:
                break

        for job in jobs_to_remove:
            remaining_jobs.remove(job)

        if current_batch:
            batch_time = max(job.print_time for job in current_batch)
            total_time += batch_time

            batch_ids = [job.id for job in current_batch]
            print_order.extend(batch_ids)

        elif remaining_jobs:
            break

    return {
        "print_order": print_order,
        "total_time": total_time
    }


def test_printing_optimization():
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("\n Однаковий пріоритет")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок : {result1['print_order']}")
    print(f"Час: {result1['total_time']} хв")

    print("\n Різні пріоритети")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок : {result2['print_order']}")
    print(f"Час: {result2['total_time']} хв")

    print("\n Перевищення обмежень")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок : {result3['print_order']}")
    print(f"Час: {result3['total_time']} хв")


if __name__ == "__main__":
    test_printing_optimization()