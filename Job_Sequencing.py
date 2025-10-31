class Job:
    def __init__(self, job_id, deadline, profit):
        self.job_id = job_id
        self.deadline = deadline
        self.profit = profit
    def __repr__(self):
        return f"({self.job_id}, d={self.deadline}, p={self.profit})"
def job_sequencing(jobs):
    jobs.sort(key=lambda job: job.profit, reverse=True)
    max_deadline = max(job.deadline for job in jobs)
    slots = [None] * max_deadline
    total_profit = 0
    job_order = []
    for job in jobs:
        for slot in range(min(job.deadline, max_deadline) - 1, -1, -1):
            if slots[slot] is None:
                slots[slot] = job
                total_profit += job.profit
                job_order.append(job.job_id)
                break
    return job_order, total_profit
if __name__ == "__main__":
    jobs = [
        Job('a', 2, 100),
        Job('b', 1, 19),
        Job('c', 2, 27),
        Job('d', 1, 25),
        Job('e', 3, 15)
    ]
    sequence, max_profit = job_sequencing(jobs)
    print("Scheduled Job Order:", sequence)
    print("Total Profit:", max_profit)