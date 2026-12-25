from collections import deque
from statistics import mean, stdev


class Baseline:
    """Rolling z-score over events per time window."""

    def __init__(self, size=60, min_samples=20, z_limit=3.0, hard_ceiling=100):
        self.history = deque(maxlen=size)
        self.min_samples = min_samples
        self.z_limit = z_limit
        self.hard_ceiling = hard_ceiling

    def check(self, count):
        suspicious = count >= self.hard_ceiling
        if not suspicious and len(self.history) >= self.min_samples:
            spread = max(stdev(self.history), 1.0)
            suspicious = (count - mean(self.history)) / spread > self.z_limit
        if not suspicious:  # never learn from suspicious windows
            self.history.append(count)
        return suspicious
