from collections import deque
import heapq
import math
import copy
import numpy as np

class Food_Problem:
    def __init__(self, problem_grid, initial_position):
        self.grid = problem_grid
        self.num_rows = len(self.grid)
        self.num_cols = len(self.grid)
        self.actions = ["n", "w", "s", "e"]
        self.startState = (initial_position, self.SearchForFood())
        
    def pushPriorityQueue(self, priority_queue, new_entry):
        was_updated = False

        for existing_entry in priority_queue:
            if existing_entry[1] == new_entry[1]:
                was_updated = True
                if new_entry[0] < existing_entry[0]:
                    priority_queue[priority_queue.index(existing_entry)] = new_entry
                    break

        if not was_updated:
            heapq.heappush(priority_queue, new_entry)    

    def getDirectionFromAction(self, move_action):
        if move_action == "n":
            return (-1, 0)
        elif move_action == "w":
            return (0, -1)
        elif move_action == "s":
            return (1, 0)
        elif move_action == "e":
            return (0, 1)
        
    def isWall(self, current_x, current_y):
        if current_x == -1 or current_y == -1 or current_x == self.num_rows or current_y == self.num_cols:
            return True
        elif self.grid[current_x][current_y] == 1:
            return True
        else:
            return False
        
    def SearchForFood(self):
        food_locations_grid = copy.deepcopy(self.grid)
        for row_index in range(self.num_rows):
            for col_index in range(self.num_cols):
                if self.grid[row_index][col_index] > 2:
                    food_locations_grid[row_index][col_index] = 1
                else:
                    food_locations_grid[row_index][col_index] = 0
        
        return food_locations_grid
        
    def getSuccessors(self, current_state):
        possible_successors = []
        agent_x, agent_y = current_state[0]
        
        for next_action in self.actions:
            delta_x, delta_y = self.getDirectionFromAction(next_action)
            next_x_pos = agent_x + delta_x
            next_y_pos = agent_y + delta_y
            
            if not self.isWall(next_x_pos, next_y_pos):
                movement_cost = 1
                next_position_state = (next_x_pos, next_y_pos)
                
                successor_food_grid = copy.deepcopy(current_state[1])           
                
                successor_food_grid[next_x_pos][next_y_pos] = 0
                
                possible_successors.append((next_action, (next_position_state, successor_food_grid), movement_cost)) 
                
        return possible_successors
    

    def getHeuristics(self, current_state, heuristic_type="manhattan"):
        pass
        return 0 
    
    
    def isGoalState(self, current_state):
        total_food_value = 0
        for grid_row in current_state[1]:
            total_food_value += sum(grid_row)
            
        if total_food_value == 0:
            return True
        return False
    
    
    def dfs(self):
        max_queue_size = 0
        search_queue = deque()
        starting_node = (self.startState, [])
        search_queue.append(starting_node)
        
        visited_states = []
        
        loop_counter = 0

        while search_queue:
            current_node = search_queue.pop()            
            current_state, path_to_current_state = current_node
            
            if (self.isGoalState(current_state)):
                return (path_to_current_state, visited_states)
            else:
                successor_list = self.getSuccessors(current_state)
                
                for successor_entry in successor_list:
                    action_to_successor, new_state, step_cost = successor_entry
                    new_action_path = path_to_current_state + [action_to_successor]

                    is_in_queue = False
                    for state_in_queue, action_in_queue in search_queue:
                        if state_in_queue == new_state:
                            is_in_queue = True
                            break

                    if (not is_in_queue) and (new_state not in visited_states):
                        search_queue.append((new_state, new_action_path))            

                if current_state not in visited_states:
                    visited_states += [current_state]
                    
            max_queue_size = max(max_queue_size, len(search_queue))
            loop_counter = loop_counter + 1
            
        return False
    
    def bfs(self):
        max_queue_size = 0
        search_queue = deque()
        starting_node = (self.startState, [])
        search_queue.append(starting_node)
        
        visited_states = []
        
        loop_counter = 0

        while search_queue:
            current_node = search_queue.popleft()            
            current_state, path_to_current_state = current_node
            
            if (self.isGoalState(current_state)):
                return (path_to_current_state, visited_states)
            else:
                successor_list = self.getSuccessors(current_state)
                
                for successor_entry in successor_list:
                    action_to_successor, new_state, step_cost = successor_entry
                    new_action_path = path_to_current_state + [action_to_successor]

                    is_in_queue = False
                    for state_in_queue, action_in_queue in search_queue:
                        if state_in_queue == new_state:
                            is_in_queue = True
                            break

                    if (not is_in_queue) and (new_state not in visited_states):
                        search_queue.append((new_state, new_action_path))            

                if current_state not in visited_states:
                    visited_states += [current_state]
                    
            max_queue_size = max(max_queue_size, len(search_queue))
            loop_counter = loop_counter + 1
            
        return False