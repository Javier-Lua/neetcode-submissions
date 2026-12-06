from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        # Use set when value is not needed for all keys
        self.following = defaultdict(set)
        self.timestamp = 0 # global timestamp to keep track of every tweet across users

    def postTweet(self, userId: int, tweetId: int) -> None:
        # Each tweet has a unique timestamp across all users
        self.tweets[userId].append((self.timestamp, tweetId, userId))
        self.timestamp -= 1 # max heap, higher abs value on top

    def getNewsFeed(self, userId: int) -> List[int]:
        # Obtain the most recent tweet from all related users and
        # push to max heap. Whenever the heap is popped
        # at every iteration, push the next recent
        # tweet into the max heap for that same user.
        # Repeat the popping until either the heap is empty
        # or the result of tweet Ids hit 10.
        current_pointers = defaultdict(int)
        max_heap, res = [], []
        following = self.following[userId].copy() # Set of userIds that follow userId
        following.add(userId)
        for uid in following:
            if self.tweets[uid]:
                heapq.heappush(max_heap, self.tweets[uid][current_pointers[uid] - 1])
        while len(res) < 10 and max_heap:
            timestamp, tweetId, uid = heapq.heappop(max_heap)
            res.append(tweetId)
            current_pointers[uid] -= 1
            if current_pointers[uid] - 1 >= -len(self.tweets[uid]):
                heapq.heappush(max_heap, self.tweets[uid][current_pointers[uid] - 1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)