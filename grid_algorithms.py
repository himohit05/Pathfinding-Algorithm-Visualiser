import heapq
from collections import deque
from itertools import count

def heuristic(a,b):
    return abs(a.row-b.row)+abs(a.col-b.col)

EXPLORED_COLOR = (255, 0, 0)  
PATH_COLOR = (0, 255, 0)          


class BaseRunner:
    def __init__(self):
        self.explored_edges=[]
        self.path=[]
        self.finished=False
        self.unreachable = False

    def mark_explored(self, node):

        if node != self.start and node != self.end:
            node.color = EXPLORED_COLOR

    def build_path(self,came,start,end):

        node=end

        while node in came:

            self.path.append((node.row,node.col))

            if node != start and node != end:
                node.color = PATH_COLOR

            node=came[node]

        self.path.append((start.row,start.col))
        self.path.reverse()


class DijkstraRunner(BaseRunner):

    def __init__(self,grid,start,end):
        super().__init__()
        self.start=start
        self.end=end
        self.dist={start:0}
        self.counter = count()
        self.pq=[(0, next(self.counter), start)]
        self.came={}

    def step(self):
        if self.finished:
            return

        if not self.pq:
            self.finished = True
            self.unreachable = True
            return

        cost,_,current=heapq.heappop(self.pq)
        self.mark_explored(current)

        if current==self.end:
            self.build_path(self.came,self.start,self.end)
            self.finished=True
            return

        for n in current.neighbors:
            self.explored_edges.append((current,n))

            new=cost+1
            if n not in self.dist or new<self.dist[n]:
                self.dist[n]=new
                self.came[n]=current
                heapq.heappush(self.pq,(new, next(self.counter), n))


class AStarRunner(BaseRunner):

    def __init__(self,grid,start,end):
        super().__init__()
        self.start=start
        self.end=end
        self.g={start:0}
        self.counter = count()
        self.pq=[(0, next(self.counter), start)]
        self.came={}

    def step(self):
        if self.finished:
            return

        if not self.pq:
            self.finished = True
            self.unreachable = True
            return

        _,_,current=heapq.heappop(self.pq)
        self.mark_explored(current)

        if current==self.end:
            self.build_path(self.came,self.start,self.end)
            self.finished=True
            return

        for n in current.neighbors:
            self.explored_edges.append((current,n))

            new=self.g[current]+1
            if n not in self.g or new<self.g[n]:
                self.g[n]=new
                self.came[n]=current
                heapq.heappush(
                    self.pq,
                    (new+heuristic(n,self.end), next(self.counter), n)
                )


class BFSRunner(BaseRunner):

    def __init__(self,grid,start,end):
        super().__init__()
        self.queue=deque([start])
        self.visited={start}
        self.came={}
        self.start=start
        self.end=end

    def step(self):
        if self.finished:
            return

        if not self.queue:
            self.finished = True
            self.unreachable = True
            return

        current=self.queue.popleft()
        self.mark_explored(current)

        if current==self.end:
            self.build_path(self.came,self.start,self.end)
            self.finished=True
            return

        for n in current.neighbors:
            self.explored_edges.append((current,n))

            if n not in self.visited:
                self.visited.add(n)
                self.came[n]=current
                self.queue.append(n)


class DFSRunner(BaseRunner):

    def __init__(self,grid,start,end):
        super().__init__()
        self.stack=[start]
        self.visited={start}
        self.came={}
        self.start=start
        self.end=end

    def step(self):
        if self.finished:
            return

        if not self.stack:
            self.finished = True
            self.unreachable = True
            return

        current=self.stack.pop()
        self.mark_explored(current)

        if current==self.end:
            self.build_path(self.came,self.start,self.end)
            self.finished=True
            return

        for n in current.neighbors:
            self.explored_edges.append((current,n))

            if n not in self.visited:
                self.visited.add(n)
                self.came[n]=current
                self.stack.append(n)


class GreedyRunner(BaseRunner):

    def __init__(self,grid,start,end):
        super().__init__()
        self.counter = count()
        self.open=[(0, next(self.counter), start)]
        self.visited=set()
        self.came={}
        self.start=start
        self.end=end

    def step(self):
        if self.finished:
            return

        if not self.open:
            self.finished = True
            self.unreachable = True
            return

        _,_,current=heapq.heappop(self.open)

        if current in self.visited: return
        self.visited.add(current)
        self.mark_explored(current)

        if current==self.end:
            self.build_path(self.came,self.start,self.end)
            self.finished=True
            return

        for n in current.neighbors:
            self.explored_edges.append((current,n))

            if n not in self.visited:
                heapq.heappush(
                    self.open,
                    (heuristic(n,self.end), next(self.counter), n)
                )
                self.came[n]=current


class BidirectionalRunner(BaseRunner):

    def __init__(self,grid,start,end):
        super().__init__()

        self.start=start
        self.end=end

        self.fq=deque([start])
        self.bq=deque([end])

        self.fv={start}
        self.bv={end}

        self.fp={}
        self.bp={}

    def step(self):

        if self.finished:
            return

        if not self.fq and not self.bq:
            self.finished = True
            self.unreachable = True
            return

        if self.fq:
            cur=self.fq.popleft()
            self.mark_explored(cur)

            for n in cur.neighbors:
                self.explored_edges.append((cur,n))

                if n not in self.fv:
                    self.fv.add(n)
                    self.fp[n]=cur
                    self.fq.append(n)

                    if n in self.bv:
                        self.build(n)
                        return

        if self.bq:
            cur=self.bq.popleft()
            self.mark_explored(cur)

            for n in cur.neighbors:
                self.explored_edges.append((cur,n))

                if n not in self.bv:
                    self.bv.add(n)
                    self.bp[n]=cur
                    self.bq.append(n)

                    if n in self.fv:
                        self.build(n)
                        return

    def build(self,meet):

        node=meet

        while node in self.fp:

            self.path.append((node.row,node.col))

            if node != self.start and node != self.end:
                node.color = PATH_COLOR

            node=self.fp[node]

        self.path.reverse()

        node=meet

        while node in self.bp:

            node=self.bp[node]
            self.path.append((node.row,node.col))

            if node != self.start and node != self.end:
                node.color = PATH_COLOR

        self.finished=True
