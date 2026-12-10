# ECE 569: US/Canada Border Map Coloring via QUBO



import numpy as np
import dwavebinarycsp
from neal import SimulatedAnnealingSampler





# US/Canada border areas
nodes = [
    "AK", "WA", "ID", "MT", "ND", "MN", "MI", "OH", "PA", "NY", "VT", "NH", "ME",
    "YT", "BC", "AB", "SK", "MB", "ON", "QC", "NB"
]

# states/regions that share a border
neighbours = [
    # US borders
    ("WA", "ID"), ("ID", "MT"), ("MT", "ND"), ("ND", "MN"), 
    ("MI", "OH"), ("OH", "PA"), ("PA", "NY"), ("NY", "VT"), 
    ("VT", "NH"), ("NH", "ME"),
    
    # Canada borders
    ("YT", "BC"), ("BC", "AB"), ("AB", "SK"), ("SK", "MB"), 
    ("MB", "ON"), ("ON", "QC"), ("QC", "NB"),
    
    # iinternational borders
    ("AK", "YT"), ("AK", "BC"), ("WA", "BC"), ("ID", "BC"),
    ("MT", "BC"), ("MT", "AB"), ("MT", "SK"), ("ND", "SK"), 
    ("ND", "MB"), ("MN", "MB"), ("MN", "ON"), ("MI", "ON"),
    ("OH", "ON"), ("PA", "ON"), ("NY", "ON"), ("NY", "QC"),
    ("VT", "QC"), ("NH", "QC"), ("ME", "QC"), ("ME", "NB")
]


sampler = SimulatedAnnealingSampler()


with open('output.txt', 'w') as f:
    f.write("--- MAP COLORING LOG ---\n")

# iterate down from 5 colors to find the true minimum
for num_colors in [5, 4, 3, 2, 1]:
    msg_start = f"\n testing with {num_colors} colors "
    print(msg_start)
    
    csp = dwavebinarycsp.ConstraintSatisfactionProblem(dwavebinarycsp.BINARY)
    
    # create the valid configurations
    select_one = set()
    for i in range(num_colors):
        state = [0] * num_colors
        state[i] = 1
        select_one.add(tuple(state))
        
    # one color constraint per node
    for node in nodes:
        node_vars = [f"{node}_{c}" for c in range(num_colors)]
        csp.add_constraint(select_one, node_vars)
        
    # no color sharing between neighbours
    not_both = {(0, 1), (1, 0), (0, 0)}
    for u, v in neighbours:
        for c in range(num_colors):
            csp.add_constraint(not_both, {f"{u}_{c}", f"{v}_{c}"})
            
    # solve
    try:
        bqm = dwavebinarycsp.stitch(csp)
    except Exception:
        print("failed to stitch ")
        continue
        
    solution = sampler.sample(bqm, num_reads=500)
    best_solution = solution.first.sample
    energy = solution.first.energy
    
    msg_energy = f"Lowest energy found: {energy}"
    print(msg_energy)
    
    if csp.check(best_solution) and energy == 0.0:
        msg_result = f"Success: the graph can be colored with {num_colors} colors"
        print(msg_result)

        # add logs to output 
        with open('output.txt', 'a') as f:
            f.write(msg_start + "\n" + msg_energy + "\n" + msg_result + "\n")
            
            # if we hit 3 colors (the minimum) write out the node list
            if num_colors == 3:
                f.write("\ncolor assignment for minimum 3 colors:\n")
                for node in nodes:
                    assigned = [c for c in range(num_colors) if best_solution[f"{node}_{c}"] == 1]
                    f.write(f"{node}: Color {assigned[0]}\n")
    else:
        msg_result = f"Fail: {num_colors} colors is not enough to hit an energy of 0.0.\nThe minimum number of colors required is {num_colors + 1}."
        print(msg_result)
        
        # fail message
        with open('output.txt', 'a') as f:
            f.write(msg_start + "\n" + msg_energy + "\n" + msg_result + "\n")
        break