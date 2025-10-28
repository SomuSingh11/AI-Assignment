from typing import List, Dict, Tuple

# -----------------------------
# Representation & Utilities
# -----------------------------
Peg = List[int]         
State = Dict[str, Peg]   
Move = Tuple[int, str, str] 

def create_initial_state(N: int) -> State:
    return {'S': list(range(N, 0, -1)), 'A': [], 'D': []}

def top_of(peg: Peg) -> int:
    return peg[-1] if peg else float('inf')

def on_disk(state: State, disk: int, peg_name: str) -> bool:
    return disk in state[peg_name]

def is_top(state: State, disk: int, peg_name: str) -> bool:
    peg = state[peg_name]
    return bool(peg) and peg[-1] == disk

def move_is_legal(state: State, disk: int, from_p: str, to_p: str) -> bool:
    if not on_disk(state, disk, from_p): 
        return False
    if not is_top(state, disk, from_p):
        return False
    return top_of(state[to_p]) > disk

def apply_move(state: State, move: Move):
    disk, fr, to = move
    state[fr].pop()
    state[to].append(disk)

# -----------------------------
# MEA Solver
# -----------------------------
class MEASolver:
    def __init__(self, state: State):
        self.state = state
        self.moves: List[Move] = []
        self.trace: List[str] = []  
    
    def log(self, s: str):
        self.trace.append(s)
    
    def goal_on(self, disk: int, peg: str) -> bool:
        return on_disk(self.state, disk, peg)
    
    def choose_operator_for(self, disk: int, from_p: str, to_p: str) -> Move:
        return (disk, from_p, to_p)
    
    def achieve(self, disk: int, target_peg: str, aux_peg: str, verbose=False):
        """Means-End style routine to ensure disk is on target_peg."""
        current_peg = self.find_disk(disk)
        if current_peg == target_peg:
            if verbose: self.log(f"[noop] Disk D{disk} already on {target_peg}")
            return
        
        op = self.choose_operator_for(disk, current_peg, target_peg)
        if verbose: self.log(f"Goal: On(D{disk}, {target_peg}). Operator: Move(D{disk}, {current_peg}->{target_peg})")
        
        if not is_top(self.state, disk, current_peg):
            peg_stack = self.state[current_peg]
            idx = peg_stack.index(disk)
            above_disks = peg_stack[idx+1:][::-1]
            for d in above_disks:
                if verbose: self.log(f"Subgoal: Make D{d} clear by moving it to {aux_peg}")
                other_peg = self.find_other_peg(current_peg, target_peg, aux_peg, d)
                self.achieve(d, aux_peg, other_peg, verbose)
        
        if not move_is_legal(self.state, disk, current_peg, target_peg):
            # there is a smaller disk on target_peg's top; move it elsewhere (usually to aux)
            top_disk = self.state[target_peg][-1] if self.state[target_peg] else None
            if top_disk is not None and top_disk < disk:
                # move that top_disk to some other peg (the remaining peg)
                other = self.find_other_peg(current_peg, target_peg, aux_peg, top_disk)
                if verbose: self.log(f"Subgoal: Clear target {target_peg} by moving top D{top_disk} to {other}")
                self.achieve(top_disk, other, current_peg, verbose)
        
        # Finally, execute the operator
        if move_is_legal(self.state, disk, current_peg, target_peg):
            if verbose: self.log(f"EXECUTE: Move(D{disk}, {current_peg} -> {target_peg})")
            apply_move(self.state, (disk, current_peg, target_peg))
            self.moves.append((disk, current_peg, target_peg))
        else:
            # Should not happen for Towers of Hanoi if subgoals done correctly
            raise RuntimeError(f"Cannot execute move Move(D{disk},{current_peg}->{target_peg}) — preconditions unsatisfied")
    
    def find_disk(self, disk: int) -> str:
        for peg in ['S','A','D']:
            if disk in self.state[peg]:
                return peg
        raise ValueError("Disk not found")
    
    def find_other_peg(self, from_p: str, to_p: str, aux_p: str, disk:int) -> str:
        # return peg name that is neither from_p nor to_p
        for peg in ['S','A','D']:
            if peg != from_p and peg != to_p:
                return peg
        return aux_p
    
    def solve_n_disks(self, N: int, verbose=False):
        self.moves = []
        self.trace = []
        def driver(k, src, dst, aux):
            if k == 0: 
                return
            driver(k-1, src, aux, dst)
            self.achieve(k, dst, aux, verbose)
            driver(k-1, aux, dst, src)
        driver(N, 'S', 'D', 'A')
        return self.moves, self.trace

# -----------------------------
# Run & Example
# -----------------------------
if __name__ == "__main__":
    N = 3
    initial = create_initial_state(N)
    solver = MEASolver(initial)
    moves, trace = solver.solve_n_disks(N, verbose=True)
    
    print("=== MEA-based Towers of Hanoi (N =", N, ") ===\nInitial state:")
    print(initial)
    print("\nTrace (subgoals & actions):")
    for line in trace:
        print(line)
    print("\nFinal move sequence:")
    for i, m in enumerate(moves, 1):
        print(f"{i}: Move D{m[0]} {m[1]} -> {m[2]}")
    print("\nFinal state:")
    print(solver.state)
