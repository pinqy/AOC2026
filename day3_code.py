##########################################################
# Part 1
# How many squares does the map contain?
#
# Part 2
# Allowing for rotated squares, 
# how many squares does the map contain?
# 
# Map at day3_input.txt
##########################################################

TREE = '#'

map = []
map_file = 'day3_input.txt'
with open(map_file, 'r') as file:
  for line in file:
    map.append(line.strip())

# Part 1
squares = 0
for r in range(len(map)-1):
  for c in range(len(map[0])-1):
    if map[r][c] == TREE:
      for r1 in range(r+1,len(map)): # check for any trees below to get possible side len
        if map[r1][c] == TREE:
          side = r1-r
          c1 = c + side
          if c1 < len(map[0]): # make sure square is even possible
            if map[r][c1] == TREE and map[r1][c1] == TREE:
              squares += 1

print(f"{str(squares)} grid-aligned squares on the map")

# Part 2
def valid_coord(c):
  return c[0] >= 0 and c[0] < len(map) and c[1] >= 0 and c[1] < len(map[0])

all_squares = 0
for r in range(len(map)-1):
  for c in range(len(map[0])-1):
    if map[r][c] == TREE:
      for r1 in range(r+1,len(map)): # check for any trees below/left to get possible side len and dir
        for c1 in range(c, -1, -1):
          if map[r1][c1] == TREE: # use "vectors" to find the other two coords
            v1 = (r1-r,c1-c)
            v2 = (-1*v1[1],v1[0])
            coord2 = (r1+v2[0], c1+v2[1])
            coord3 = (r+v2[0], c+v2[1])
            if valid_coord(coord2) and valid_coord(coord3) and map[coord2[0]][coord2[1]] == TREE and map[coord3[0]][coord3[1]] == TREE:
              all_squares += 1

print(f"{str(all_squares)} total squares on the map")


