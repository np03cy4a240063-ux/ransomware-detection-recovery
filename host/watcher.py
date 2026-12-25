import sys
import time

from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

from baseline import Baseline

WINDOW_SECONDS = 10


class Counter(FileSystemEventHandler):
    def __init__(self):
        self.count = 0

    def on_any_event(self, event):
        if not event.is_directory and event.event_type in {"created", "modified", "moved", "deleted"}:
            self.count += 1


def main(folder):
    counter, baseline = Counter(), Baseline()
    observer = Observer()
    observer.schedule(counter, folder, recursive=True)
    observer.start()
    try:
        while True:
            time.sleep(WINDOW_SECONDS)
            count, counter.count = counter.count, 0
            label = "SUSPICIOUS" if baseline.check(count) else "normal"
            print(f"{time.strftime('%H:%M:%S')} events={count} {label}", flush=True)
    except KeyboardInterrupt:
        pass
    finally:
        observer.stop()
        observer.join()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python host/watcher.py <folder>")
    main(sys.argv[1])
