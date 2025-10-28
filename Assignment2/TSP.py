import math
import random
import copy

# -----------------------------------------
# Utility Functions
# -----------------------------------------

def distance(city1, city2):
    """Euclidean distance between two cities"""
    return math.sqrt((city1[0] - city2[0])**2 + (city1[1] - city2[1])**2)

def total_distance(tour, cities):
    """Calculate total tour distance (complete cycle)"""
    dist = 0
    for i in range(len(tour)):
        dist += distance(cities[tour[i]], cities[tour[(i + 1) % len(tour)]])
    return dist

def generate_random_tour(n):
    """Generate a random tour of n cities"""
    tour = list(range(n))
    random.shuffle(tour)
    return tour

def two_opt_swap(tour):
    """Generate a neighbor using 2-opt swap"""
    a, b = sorted(random.sample(range(len(tour)), 2))
    new_tour = tour[:a] + tour[a:b+1][::-1] + tour[b+1:]
    return new_tour

# -----------------------------------------
# Hill Climbing Algorithm
# -----------------------------------------
def hill_climbing_tsp(cities, max_iter=1000):
    current_tour = generate_random_tour(len(cities))
    current_cost = total_distance(current_tour, cities)

    for _ in range(max_iter):
        neighbor = two_opt_swap(current_tour)
        neighbor_cost = total_distance(neighbor, cities)

        if neighbor_cost < current_cost:
            current_tour, current_cost = neighbor, neighbor_cost

    return current_tour, current_cost

# -----------------------------------------
# Simulated Annealing Algorithm
# -----------------------------------------
def simulated_annealing_tsp(cities, T_initial=1000, T_min=1e-3, cooling_rate=0.995):
    current_tour = generate_random_tour(len(cities))
    current_cost = total_distance(current_tour, cities)
    best_tour = copy.deepcopy(current_tour)
    best_cost = current_cost

    T = T_initial
    iteration = 0

    while T > T_min:
        iteration += 1
        new_tour = two_opt_swap(current_tour)
        new_cost = total_distance(new_tour, cities)
        delta_E = new_cost - current_cost

        # Accept better solutions OR worse ones with probability exp(-ΔE/T)
        if delta_E < 0 or random.random() < math.exp(-delta_E / T):
            current_tour, current_cost = new_tour, new_cost

        if current_cost < best_cost:
            best_tour, best_cost = copy.deepcopy(current_tour), current_cost

        # Cool down
        T *= cooling_rate

    return best_tour, best_cost

# -----------------------------------------
# Run Example
# -----------------------------------------
if __name__ == "__main__":
    random.seed(42)

    # Generate 10 random cities (x, y) coordinates
    num_cities = 10
    
    cities = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(num_cities)]

    print("Cities (x, y):")
    for i, c in enumerate(cities):
        print(f"City {i}: {c}")

    print("\n--- Hill Climbing ---")
    hc_tour, hc_cost = hill_climbing_tsp(cities)
    print("Best Tour:", hc_tour)
    print(f"Total Distance: {hc_cost:.2f}")

    print("\n--- Simulated Annealing ---")
    sa_tour, sa_cost = simulated_annealing_tsp(cities)
    print("Best Tour:", sa_tour)
    print(f"Total Distance: {sa_cost:.2f}")

    print("\n--- Comparison ---")
    print(f"Hill Climbing Cost: {hc_cost:.2f}")
    print(f"Simulated Annealing Cost: {sa_cost:.2f}")
    if sa_cost < hc_cost:
        print("✅ Simulated Annealing found a better tour (escaped local minima).")
    else:
        print("⚠️ Hill Climbing performed similarly or better (possible lucky start).")
