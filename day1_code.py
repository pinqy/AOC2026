##########################################################
# Part 1
# Analyze your list of IDs. What do you get if you 
# multiply together the three IDs which appear most often?
#
# Part 2
# Analyze your list of IDs. What do you get if you 
# multiply together the three IDs which appear least often?
# 
# ID list at day1_input.txt
##########################################################

id_cts = {}
ids_file = 'day1_input.txt'
with open(ids_file, 'r') as file:
  for line in file:
    id = line.strip()
    if id in id_cts:
      id_cts[id] = id_cts[id] + 1
    else:
      id_cts[id] = 1

def process_id(comp, l: list, new):
  if comp(id_cts[new], id_cts[l[0]]):
    l.insert(0, new)
    l.pop()
  elif comp(id_cts[new], id_cts[l[1]]):
    l.insert(1, new)
    l.pop()
  elif comp(id_cts[new], id_cts[l[2]]):
    l.pop()
    l.append(new)

ids = [i for i in id_cts.keys()]

tops = [ids[0], ids[0], ids[0]]
bottoms = [ids[0], ids[0], ids[0]]

for id in ids[1:]:
  process_id((lambda x,y: True if x > y else False), tops, id)
  process_id((lambda x,y: True if x < y else False), bottoms, id)

print(f"Tops: {str(int(tops[0]) * int(tops[1]) * int(tops[2]))}")
print(f"Bottoms: {str(int(bottoms[0]) * int(bottoms[1]) * int(bottoms[2]))}")
