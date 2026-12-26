"""Synthetic GPU rack. Each step is one second. Power values in watts."""
import csv
import sys
from math import sqrt

def simulate(work, cap, policy):
    # One divisible queue per GPU, one work unit per second at full power.
    left = list(work)
    idle, dynamic = 60, 540
    base = len(left)*idle
    if not left or min(left)<=0 or cap<=base or policy not in ('static','adaptive'):
        raise ValueError('Invalid workload, cap or policy')
    second = 0
    while any(left):
        active = sum(x>0 for x in left)
        shares = active if policy=='adaptive' else len(left)
        budget = min(dynamic, (cap-base)/shares)
        # Hypothetical concave throughput curve. No real GPU calibration.
        speed = sqrt(budget/dynamic)
        used = base
        for i,remaining in enumerate(left):
            completed = min(remaining,speed)
            used += budget * completed/speed
            left[i] = remaining-completed
        second += 1
        yield second, active, used, sum(left)

if __name__=='__main__':
    writer=csv.writer(sys.stdout)
    writer.writerow(['policy','second','active','average_W','work_left'])
    for mode in ('static','adaptive'):
        for row in simulate([4,5,6,10,14,18,25,45],3000,mode):
            writer.writerow([mode,*row])
