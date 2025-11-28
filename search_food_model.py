#install numpy using: pip install numpy

from collections import deque
import heapq
import math
import copy
import numpy as np

class Search_Food_Problem:
    def __init__(self, grid, startState, goalState):
        self.grid = grid
        self.num_rows = len(self.grid)
        self.num_cols = len(self.grid)
        self.actions = ["n", "w", "s", "e"]
        self.startState = (startState, self.SearchForFood())
        self.goalState = goalState
        
    def SearchForFood(self):
        food_locations_grid = copy.deepcopy(self.grid)
        for row_index in range(self.num_rows):
            for col_index in range(self.num_cols):
                if self.grid[row_index][col_index] > 2:
                    food_locations_grid[row_index][col_index] = 1
                else:
                    food_locations_grid[row_index][col_index] = 0
        return food_locations_grid
        
    def pushPriorityQueue(self, pq, node):  
        updated = False

        for n in pq:
            if n[1] == node[1]:
                updated = True
                if node[0] < n[0]:
                    pq[pq.index(n)] = node
                    break

        if not updated:
            heapq.heappush(pq, node)    

    def getDirectionFromAction(self, action):
        if action == "n":
            return (-1, 0)
        elif action == "w":
            return (0, -1)
        elif action == "s":
            return (1, 0)
        elif action == "e":
            return (0, 1)
        
    def isWall(self, x, y):
        if x == -1 or y == -1 or x == self.num_rows or y == self.num_cols:
            return True
        elif self.grid[x][y] == 1:
            return True
        else:
            return False
        
    def getSuccessors(self, state):
        successors = []
        x, y = state[0]
        
        for action in self.actions:
            dx, dy = self.getDirectionFromAction(action)
            nextX = x + dx
            nextY = y + dy
            
            if not self.isWall(nextX, nextY):
                cost = 1
                succState = (nextX, nextY)
                i = 0
                succFoodGrid = copy.deepcopy(state[1])           
                
                succFoodGrid[nextX][nextY] = 0
                
                successors.append((action, (succState, succFoodGrid), cost))  
        return successors
    
    def getHeuristics(self, state, heuristic="manhattan"):
        pass
        return 0 
        
    def isGoalState(self, state):
        food_sum = 0
        for row in state[1]:
            food_sum += sum(row)
            
        food_eaten_goal = (food_sum == 0)
        position_goal = (state[0] == self.goalState)
        
        if food_eaten_goal and position_goal:
            return True
        return False
        
    def dfs(self):
        max_frontiers_size = 0
        frontiers = deque()
        startNode = (self.startState, [])
        frontiers.append(startNode)
        
        exploredStates = []
        
        i = 0

        while frontiers:
            node = frontiers.pop()            
            currState, currAction = node
            
            if (self.isGoalState(currState)):
                return (currAction, exploredStates)
            else:
                states = self.getSuccessors(currState)
                
                for state in states:
                    succAction, newState, cost = state
                    newAction = currAction + [succAction]

                    FrontierExists = False
                    for s, a in frontiers:
                        if s == newState:
                            FrontierExists = True
                            break

                    if (not FrontierExists) and (newState not in exploredStates):
                        frontiers.append((newState, newAction))            

                if currState not in exploredStates:
                    exploredStates += [currState]
                    
            max_frontiers_size = max(max_frontiers_size, len(frontiers))
            i = i + 1
            
        return False
    
    def bfs(self):
        max_frontiers_size = 0
        frontiers = deque()
        startNode = (self.startState, [])
        frontiers.append(startNode)
        
        exploredStates = []
        
        i = 0

        while frontiers:
            node = frontiers.popleft()            
            currState, currAction = node
            
            if (self.isGoalState(currState)):
                return (currAction, exploredStates)
            else:
                states = self.getSuccessors(currState)
                
                for state in states:
                    succAction, newState, cost = state
                    newAction = currAction + [succAction]

                    FrontierExists = False
                    for s, a in frontiers:
                        if s == newState:
                            FrontierExists = True
                            break

                    if (not FrontierExists) and (newState not in exploredStates):
                        frontiers.append((newState, newAction))            

                if currState not in exploredStates:
                    exploredStates += [currState]
                    
            max_frontiers_size = max(max_frontiers_size, len(frontiers))
            i = i + 1
            
        return False