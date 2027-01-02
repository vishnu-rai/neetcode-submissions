import heapq
from collections import defaultdict
class Twitter:

    def __init__(self):
        self.data=defaultdict(list)
        self.priority=1
        self.following=defaultdict(set)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        heapq.heappush(self.data[userId],(-1*(self.priority),tweetId))
        self.priority+=1

    def getNewsFeed(self, userId: int) -> List[int]:
        heap=[]
        ids=set()
        ids.add(userId)
        for user in self.following[userId]:
            ids.add(user)
        for user in ids:
            for p,tweet in self.data[user]:
                heapq.heappush(heap,(p,tweet))
        ans=[]
        c=0
        while c<10 and heap:
            p,tweet=heapq.heappop(heap)
            ans.append(tweet)
            c+=1
        return ans

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
        
