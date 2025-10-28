from collections import deque

# --------------------------------------------
# Define Map and Colors
# --------------------------------------------
variables = ["WA", "NT", "SA", "Q", "NSW", "V", "T"]
domains = {v: ["Red", "Green", "Blue"] for v in variables}

# Neighbors (Australia Map)
neighbors = {
    "WA": ["NT", "SA"],
    "NT": ["WA", "SA", "Q"],
    "SA": ["WA", "NT", "Q", "NSW", "V"],
    "Q": ["NT", "SA", "NSW"],
    "NSW": ["Q", "SA", "V"],
    "V": ["SA", "NSW"],
    "T": []
}

# --------------------------------------------
# Constraint: Adjacent regions ≠ same color
# --------------------------------------------
def is_consistent(var, value, assignment):
    for neighbor in neighbors[var]:
        if neighbor in assignment and assignment[neighbor] == value:
            return False
    return True

# --------------------------------------------
# Forward Checking
# --------------------------------------------
def forward_checking(var, value, domains, assignment):
    local_domains = {v: list(domains[v]) for v in domains}
    for neighbor in neighbors[var]:
        if neighbor not in assignment and value in local_domains[neighbor]:
            local_domains[neighbor].remove(value)
            if not local_domains[neighbor]:
                return None  # failure: domain wiped out
    return local_domains

# --------------------------------------------
# AC-3 (Arc Consistency)
# --------------------------------------------
def ac3(domains):
    queue = deque([(xi, xj) for xi in variables for xj in neighbors[xi]])
    
    while queue:
        xi, xj = queue.popleft()
        if revise(domains, xi, xj):
            if not domains[xi]:
                return False
            for xk in neighbors[xi]:
                if xk != xj:
                    queue.append((xk, xi))
    return True

def revise(domains, xi, xj):
    revised = False
    for x in domains[xi][:]:
        if all(x == y for y in domains[xj]):
            domains[xi].remove(x)
            revised = True
    return revised

# --------------------------------------------
# Backtracking Search with Forward Checking + AC-3
# --------------------------------------------
def backtrack(assignment, domains):
    if len(assignment) == len(variables):
        return assignment
    
    unassigned = [v for v in variables if v not in assignment]
    var = unassigned[0]
    
    for value in domains[var]:
        if is_consistent(var, value, assignment):
            assignment[var] = value
            local_domains = forward_checking(var, value, domains, assignment)
            
            if local_domains is not None:
                domains_copy = {v: list(local_domains[v]) for v in local_domains}
                if ac3(domains_copy):
                    result = backtrack(assignment, domains_copy)
                    if result:
                        return result
            del assignment[var]
    
    return None

# --------------------------------------------
# MAIN EXECUTION
# --------------------------------------------
if __name__ == "__main__":
    assignment = {}
    result = backtrack(assignment, domains)
    
    print("=== Map Coloring using CSP (Backtracking + FC + AC3) ===")
    if result:
        for region in variables:
            print(f"{region} → {result[region]}")
    else:
        print("No solution found.")
