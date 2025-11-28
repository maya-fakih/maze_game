#install numpy using: pip install numpy

from collections import deque
import heapq
import math



class Corners_Problem:
    def __init__(self,grid,startState):
        self.grid=grid
        self.num_rows=len(self.grid)
        self.num_cols=len(self.grid)
        self.actions=["n","w","s","e"]
        self.startState=(startState,[0,0,0,0])
        self.goalStates=[0,0,0,0]
        self.goalLocations=[(1,1),(1,self.num_cols-2),(self.num_rows-2,1),(self.num_rows-2,self.num_cols-2)]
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
        x,y=state[0]
        
        for action in self.actions:
            dx,dy=self.getDirectionFromAction(action)
            nextX=x+dx
            nextY=y+dy
            if not self.isWall(nextX,nextY):
                cost=1
                succState=(nextX,nextY)
                i=0
                succGoalStates=list(state[1])
                for s in self.goalLocations:
                    if s == succState: succGoalStates[i]=1
                    i=i+1
                successors.append((action,(succState,succGoalStates),cost)) 
        return successors
    
    def getHeuristics(self,state,heuristic="manhattan"):
       
        return 0

 
    def isGoalState(self,state):
        
        if sum(state[1])==4:
            return True
        """
        isGoal=True
        for x in self.state[1]:
            if x==0:
                isGoal=False
        """
        return False
    def dfs(self):
        max_frontiers_size=0
        frontiers=deque()
        startNode=(self.startState,[])
        frontiers.append(startNode)
          
        exploredStates=[]
        #print("Initial Frontier: ",frontiers,"\n")

        i=0

        while frontiers:
            #print("iteration nb:",i)            
            node=frontiers.pop()            
            currState,currAction=node
         
            if (self.isGoalState(currState)):
                print(currAction)
                print("number of iterations:",i)
                print("Max frontiers size:",max_frontiers_size)
                return (currAction,exploredStates)
            else:
                states=self.getSuccessor(currState)
                #print("current state: ",currState,"->",states)
                for state in states:
                    a,s,c=state
                    newState=s   
                    newAction=currAction+[a]

                    #this part is for cyclic graphs
                    FrontierExists=False
                    for s,a in frontiers:
                        if s==newState:
                            FrontierExists=True
                            break

                    if (not FrontierExists) and (newState not in exploredStates):
                        frontiers.append((newState,newAction))                    

                if currState not in exploredStates:
                    exploredStates+=[currState]
            #print("Frontiers: ",frontiers)
            #print("Exlored States: ",exploredStates,"\n")
            max_frontiers_size=max(max_frontiers_size,len(frontiers))
            i=i+1
        print("number of iterations:",i)
        print("Max frontiers size:",max_frontiers_size)
        return False
    def bfs(self):
        max_frontiers_size=0
        frontiers=deque()
        startNode=(self.startState,[])
        frontiers.append(startNode)
          
        exploredStates=[]
        #print("Initial Frontier: ",frontiers,"\n")

        i=0
        

        while frontiers:
            #print("iteration nb:",i)            
            node=frontiers.popleft()
            
            currState,currAction=node
         
            if (self.isGoalState(currState)):
                print(currAction)
                print("number of iterations:",i)
                print("Max frontiers size:",max_frontiers_size)
                return (currAction,exploredStates)
            else:
                states=self.getSuccessor(currState)
                #print("current state: ",currState,"->",states)
                for state in states:
                    a,s,c=state
                    newState=s   
                    newAction=currAction+[a]

                    #this part is for cyclic graphs
                    FrontierExists=False
                    for s,a in frontiers:
                        if s==newState:
                            FrontierExists=True
                            break

                    if (not FrontierExists) and (newState not in exploredStates):
                        frontiers.append((newState,newAction))                    

                if currState not in exploredStates:
                    exploredStates+=[currState]
            #print("Frontiers: ",frontiers)
            #print("Exlored States: ",exploredStates,"\n")
            max_frontiers_size=max(max_frontiers_size,len(frontiers))
            i=i+1
        print("number of iterations:",i)
        print("Max frontiers size:",max_frontiers_size)
        return False

