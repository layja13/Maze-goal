from maze_solver import MazeSolverBase

class HillClimbing(MazeSolverBase): 
    """
    Hill Climbing get stuck in a local optima for the maze-goal environment
    """
    def __init__(self, environment, show_movements=False):
        super().__init__(environment)
        self.show_movements = show_movements

    def solution(self):
        y, x = self.agent_position_y, self.agent_position_x
        fitness = -self.manhattan_distance_abstract(y, x)  # negative to maximize fitness
        self.solution_steps = [(y, x)]

        while True:
            if self.environment.environment[y][x] == "G":
                return True, y, x
    
            if self.show_movements:
                self.environment.environment[y][x] = "X"
                for capa in self.environment.environment:
                    print(capa)
                print("\n\n")

            sucessors = []
            for dy, dx in self.actions:
                child_y = dy + y
                child_x = dx + x

                if self.game_on_abstract(child_y, child_x) != True:
                    continue

                child_fitness = -self.manhattan_distance_abstract(child_y, child_x) # negative to maximize fitness

                sucessors.append((child_y, child_x, child_fitness))
            
            if not sucessors:
                return False, y, x
            
            best_sucessor_y, best_sucessor_x, best_sucessor_fitness = max(sucessors, key=lambda child:child[2])

            if best_sucessor_fitness <= fitness:
                return False, y, x
                        
            y, x, fitness = best_sucessor_y, best_sucessor_x, best_sucessor_fitness
            self.solution_steps.append((y, x))
            


class SimulatedAnnealing(MazeSolverBase):
    def __init__(self, environment, k, show_movements=False):
        super().__init__(environment)
        self.show_movements = show_movements
        self.k = k
    
    def schedule(self, t):
        temperature = self.k ** t
        if temperature < 0.000001:
            return 0
        return temperature


    def solution(self):
        import random
        import math

        y, x = self.agent_position_y, self.agent_position_x

        fitness = -self.manhattan_distance_abstract(y, x)

        t = 1
        while True:
            if self.environment.environment[y][x] == "G":
                return True, y, x

            if self.show_movements:
                self.environment.environment[y][x] = "X"
                for capa in self.environment.environment:
                    print(capa)
                print("\n\n")

            T = self.schedule(t)

            if T == 0:
                return False, y, x
            
            sucessors = []
            for dy, dx in self.actions:
                child_y = dy + y
                child_x = dx + x

                if self.game_on_abstract(child_y, child_x) != True:
                    continue

                child_fitness = -self.manhattan_distance_abstract(child_y, child_x)

                sucessors.append((child_y, child_x, child_fitness))
            
            if not sucessors:
                return False, y, x

            nxt_y, nxt_x, nxt_fitness = random.choice(sucessors)

            error_diff = fitness - nxt_fitness

            if error_diff < 0:
                y, x, fitness = nxt_y, nxt_x, nxt_fitness
            else:
                prob_update = math.exp(-error_diff/T)
                if random.random() < prob_update:
                    y, x, fitness = nxt_y, nxt_x, nxt_fitness


            t += 1