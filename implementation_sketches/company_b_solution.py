import queue, threading

class ThreadPool:
    def __init__(self, num_threads):
        self.tasks = queue.Queue()
        self.workers = []
        for _ in range(num_threads):
            t = threading.Thread(target=self.worker)
            t.daemon = True
            t.start()
            self.workers.append(t)

    def worker(self):
        while True:
            img = self.tasks.get()
            process_image(img)     # process image logic function such as (resize, compress, etc.)
            self.tasks.task_done()

    def submit_task(self, img):
        self.tasks.put(img)


