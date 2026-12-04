
class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets: dict[int, list[tuple[int, int]]] = defaultdict(list)
        self.following: dict[int, set[int]] = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> list[int]:
        sources = self.following[userId] | {userId}
        heap: list[tuple[int, int, int, int]] = []
        for uid in sources:
            user_tweets = self.tweets[uid]
            if user_tweets:
                idx = len(user_tweets) - 1
                ts, tid = user_tweets[idx]
                heapq.heappush(heap, (-ts, tid, uid, idx))

        feed: list[int] = []
        while heap and len(feed) < 10:
            neg_ts, tid, uid, idx = heapq.heappop(heap)
            feed.append(tid)
            if idx > 0:
                prev_ts, prev_tid = self.tweets[uid][idx - 1]
                heapq.heappush(heap, (-prev_ts, prev_tid, uid, idx - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)