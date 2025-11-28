#install numpy using: pip install numpy

from collections import deque
import heapq
import math


class Search_Problem:
    
    def __init__(self,grid,startState,goalState):
    
        self.grid=grid
        self.num_rows=len(self.grid)
        self.num_cols=len(self.grid)
        self.startState=startState
        self.goalState=goalState
        
        self.actions=["n","w","s","e"]
    
    def pushPriorityQueue(self,pq,node):  
        updated=False

        for n in pq:
            if n[1]==node[1]:
                updated=True
                if node[0]<n[0]:
                    pq[pq.index(n)]=node
                    break

        if not updated:
            heapq.heappush(pq,node)    


    def getDirectionFromAction(self,action):
        if action=="n":
            return (-1,0)
        elif action=="w":
            return (0,-1)
        elif action=="s":
            return (1,0)
        elif action=="e":
            return (0,1)
        
    def isWall(self,x,y):
        if x==-1 or y==-1 or x==self.num_rows or y==self.num_cols:
            return True
        elif self.grid[x][y]==1:
            return True
        else:
            return False
        
    def getSuccessor(self,state):
        successors=[]
        x,y=state
        
        for action in self.actions:
            dx,dy=self.getDirectionFromAction(action)
            nextX=x+dx
            nextY=y+dy
            if not self.isWall(nextX,nextY):
                cost=1
                successors.append((action,(nextX,nextY),cost))       
            
        return successors


    def getHeuristics(self,state,heuristic="euclidean"):
        x1,y1=state
        x2,y2=self.goalState
        if (heuristic=="manhattan"):
            d=abs(x2-x1)+abs(y2-y1)
        elif (heuristic=="euclidean"):
            d=math.sqrt((x2-x1)*(x2-x1) +(y2-y1)*(y2-y1))
        return d

 
    def isGoalState(self,state):
        return (state==self.goalState)
    
    def dfs(self):
        frontiers=deque()
        startNode=(self.startState,[])
        frontiers.append(startNode)
          
        exploredStates=[]

        i=0

        while frontiers:
            node=frontiers.pop()
            currState,currAction=node
         
            if (self.isGoalState(currState)):
                print("nb of iterations:",i)
                print("solution (sequence of actions):")
                print(currAction)
                return (currAction,exploredStates)
            else:
                states=self.getSuccessor(currState)
                #print("current state: ",currState,"->",states)
                for state in states:
                    a,s,c=state
                    newState=s   
                    newAction=currAction+[a]

                    if (newState not in exploredStates):
                        frontiers.append((newState,newAction))                    

                if currState not in exploredStates:
                    exploredStates+=[currState]
            i=i+1
        #return (['w', 's', 's', 's', 's'],[(1,1),(1,2)])
        return False

   
    def bfs(self):

        frontiers=deque()
        startNode=(self.startState,[])
        frontiers.append(startNode)
          
        exploredStates=[]

        i=0

        while frontiers:
            node=frontiers.popleft()
            currState,currAction=node
         
            if (self.isGoalState(currState)):
                print("nb of iterations:",i)
                print("solution (sequence of actions):")
                print(currAction)
                return (currAction,exploredStates)
            else:
                states=self.getSuccessor(currState)
                for state in states:
                    a,s,c=state
                    newState=s   
                    newAction=currAction+[a]

                    if (newState not in exploredStates):
                        frontiers.append((newState,newAction))                    

                if currState not in exploredStates:
                    exploredStates+=[currState]
            i=i+1
            #return (['w', 's', 's', 's', 's'],[(1,1),(1,2)])
        return False
   
    def ucs(self):        
        frontiers=[]
        startNode=(0,self.startState,[])
        heapq.heappush(frontiers,startNode)        

        exploredStates=[]    

        i=0
        while len(frontiers)>0:
            currentNode=heapq.heappop(frontiers)
            currCost,currState,currAction=currentNode

            if (self.isGoalState(currState)):
                print("nb of iterations:",i)
                print("solution (sequence of actions):")
                print(currAction)
                return (currAction,exploredStates,currCost)
            else:
                nodes=self.getSuccessor(currState)
                
                for node in nodes:
                    a,s,c=node
                    newState=s
                    newAction=currAction+[a]
                    newCost=currCost+c
                    self.pushPriorityQueue(frontiers,(newCost,newState,newAction))         

                if currState not in exploredStates:
                    exploredStates+=[currState]          
            
            i=i+1         
            #return (['w', 's', 's', 's', 's'],[(1,1),(1,2)],50)
        return False
    
    def astar(self,heuristic="manhattan"):       
        frontiers=[]
        startNode=(0,self.startState,[],0)
        heapq.heappush(frontiers,startNode)        
        print("h:",self.getHeuristics(self.startState,heuristic))
        exploredStates=[]    

        print("Initial Frontier: ",frontiers,"\n")

        i=0
        while len(frontiers)>0:
            currentNode=heapq.heappop(frontiers)
            heurCost,currState,currAction,currCost=currentNode

            if (self.isGoalState(currState)):                
                print("nb of iterations:",i)
                print("solution (sequence of actions):")
                print(currAction)
                return (currAction,exploredStates,currCost)
            else:
                nodes=self.getSuccessor(currState)
                
                for node in nodes:
                    a,s,c=node
                    newState=s
                    newAction=currAction+[a]
                    newCost=currCost+c
                    newHeurCost=newCost+self.getHeuristics(newState,heuristic)
                    self.pushPriorityQueue(frontiers,(newHeurCost,newState,newAction,newCost))

                if currState not in exploredStates:
                    exploredStates+=[currState]          
            
            i=i+1         
            #return (['w', 's', 's', 's', 's'],[(1,1),(1,2)],50)
        return False

