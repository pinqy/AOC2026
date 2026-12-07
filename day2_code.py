##########################################################
# Part 1
# Starting at a red waypoint, what distance would 
# the program cause the robot to travel?
#
# Part 2
# Starting at a red waypoint, what distance would
# the rearranged program cause the robot to travel?
# 
# Program at day2_input.txt
##########################################################

program_file = "day2_input.txt"
program = ""
with open(program_file) as f:
  program = f.readline().strip()

WAYPOINTS = "roygbv"
def step(curr_pos, next_pos):
  p1 = WAYPOINTS.find(curr_pos)
  p2 = WAYPOINTS.find(next_pos)
  if p2 > p1: return p2-p1
  else: return (p2-p1) + len(WAYPOINTS)

# Part 1
pos = 'r'
distance = 0
for w in program:
  distance += step(pos, w)
  pos = w

print(f"Traveled a distance of {distance} following the original program")

# Part 2
w_cts = [0 for _ in range(len(WAYPOINTS))]
for w in program:
  w_cts[WAYPOINTS.find(w)] += 1

distance2 = w_cts[0] * 6
offset = 0
for i in range(-1, -6, -1):
  if w_cts[i] == 0: offset += 1
  else:
    distance2 += (5-offset) + 6*(w_cts[i]-1)
    offset = 0

print(f"Traveled a distance of {distance2} following the rearranged program")
