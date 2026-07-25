"""
Printer Queue Simulation
========================

Simulates an office shared printer that processes print jobs in the order
they are received (FIFO), using a Queue data structure built from scratch.

Structure:
    1. Queue           -> generic FIFO queue (enqueue, dequeue, peek, isEmpty)
    2. PrintJob        -> simple data class: employee name + number of pages
    3. PrinterQueue     -> uses Queue internally to manage/process print jobs
"""


# =============================================================================
# 1. Queue (generic, linked-list based for dynamic size)
# =============================================================================
class _Node:
    def __init__(self, value):
        self.value = value
        self.next = None


class Queue:
    """A simple FIFO queue implemented with a singly linked list."""

    def __init__(self):
        self._head = None   # front of the queue
        self._tail = None    # rear of the queue
        self._size = 0

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        node = _Node(item)
        if self._tail is None:
            self._head = self._tail = node
        else:
            self._tail.next = node
            self._tail = node
        self._size += 1

    def dequeue(self):
        """Remove and return the item at the front of the queue."""
        if self.isEmpty():
            raise IndexError("dequeue from an empty queue")
        node = self._head
        self._head = node.next
        if self._head is None:
            self._tail = None
        self._size -= 1
        return node.value

    def peek(self):
        """Return the item at the front of the queue without removing it."""
        if self.isEmpty():
            raise IndexError("peek from an empty queue")
        return self._head.value

    def isEmpty(self):
        return self._size == 0

    def size(self):
        return self._size

    def __iter__(self):
        """Allows iterating over the queue front-to-back without modifying it."""
        current = self._head
        while current:
            yield current.value
            current = current.next


# =============================================================================
# 2. PrintJob
# =============================================================================
class PrintJob:
    def __init__(self, name: str, pages: int):
        if pages <= 0:
            raise ValueError("Number of pages must be greater than 0.")
        self.name = name
        self.pages = pages

    def __str__(self):
        return f"{self.name} ({self.pages} page{'s' if self.pages != 1 else ''})"


# =============================================================================
# 3. PrinterQueue
# =============================================================================
class PrinterQueue:
    """Manages print jobs for a shared office printer, processed FIFO."""

    def __init__(self):
        self._queue = Queue()
        self._jobs_processed = 0

    def add_job(self, name: str, pages: int):
        """Add a new print job to the end of the queue."""
        job = PrintJob(name, pages)
        self._queue.enqueue(job)
        print(f"Added job: {job}")

    def process_job(self):
        """
        Process (print) the next job in line — removes it from the queue.
        Returns the processed job, or None if the queue is empty.
        """
        if self._queue.isEmpty():
            print("No jobs to process — printer queue is empty.")
            return None

        job = self._queue.dequeue()
        self._jobs_processed += 1
        print(f"Printing: {job} ... Done.")
        return job

    def process_all(self):
        """Process every job currently in the queue, one at a time."""
        if self._queue.isEmpty():
            print("No jobs to process — printer queue is empty.")
            return
        while not self._queue.isEmpty():
            self.process_job()

    def peek_next(self):
        """Show which job will be printed next without removing it."""
        if self._queue.isEmpty():
            print("Printer queue is empty — nothing is next.")
            return None
        job = self._queue.peek()
        print(f"Next up: {job}")
        return job

    def print_queue(self):
        """Display all jobs currently waiting in the queue, front to back."""
        if self._queue.isEmpty():
            print("Printer queue is empty.")
            return
        print("Current printer queue (front -> back):")
        for i, job in enumerate(self._queue, start=1):
            print(f"  {i}. {job}")

    def jobs_processed_count(self):
        return self._jobs_processed


# =============================================================================
# Test / Demo
# =============================================================================
def main():
    printer = PrinterQueue()

    print("=== Adding print jobs ===")
    printer.add_job("Achref", 5)
    printer.add_job("Sara", 2)
    printer.add_job("Marco", 10)
    printer.add_job("Lina", 1)

    print("\n=== Current queue ===")
    printer.print_queue()

    print("\n=== Peek next job ===")
    printer.peek_next()

    print("\n=== Processing one job ===")
    printer.process_job()

    print("\n=== Queue after processing one job ===")
    printer.print_queue()

    print("\n=== Processing remaining jobs ===")
    printer.process_all()

    print("\n=== Queue after processing everything ===")
    printer.print_queue()

    print("\n=== Edge case: process from an empty queue ===")
    printer.process_job()

    print(f"\nTotal jobs processed: {printer.jobs_processed_count()}")


if __name__ == "__main__":
    main()