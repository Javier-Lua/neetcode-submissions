from collections import Counter, deque
import heapq

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Keep a letter to frequency mapping/counter (hashmap)
        # To minimise cycles, pick the highest frequency
        # task first (max heap). Use a (queue) to track
        # cooling down task types, because the peek will always
        # cooldown first compared to the other tasks cooling down.
        # At every time step, check if the peek can be used again, if so,
        # pop from queue, and push to max heap. Keep and Increment time variable at every
        # step.
        task_freq = Counter()
        max_heap = []
        queue = deque([])
        cycle = 0
        for task in tasks:
            task_freq[task] += 1
        for task, freq in task_freq.items():
            max_heap.append((-freq, task))
        heapq.heapify(max_heap)

        while any(task_freq.values()):
            # Not idle
            while max_heap:
                _, top_task = heapq.heappop(max_heap)
                cycle += 1 # Process task in one cycle
                task_freq[top_task] -= 1
                cooldown_stamp = cycle + n
                if task_freq[top_task] > 0:
                    queue.append((task_freq[top_task], top_task, cooldown_stamp))
                if queue and queue[0][2] <= cycle:
                    # Cooldown is done, can push to heap for priority queuing
                    freq, task, _ = queue.popleft()
                    heapq.heappush(max_heap, (-freq, task))
            # Idle:
            cycle += 1
            if queue and queue[0][2] <= cycle:
                # Cooldown is done, can push to heap for priority queuing
                freq, task, _ = queue.popleft()
                heapq.heappush(max_heap, (-freq, task))
        
        # When all tasks are done, there is one extra 
        # idle cycle added after max_heap is empty in the last iteration
        return cycle - 1 
