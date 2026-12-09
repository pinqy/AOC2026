##########################################################
# Part 1
# What is the total number of required instructions?
#
# Part 2
# What is the fewest number of instructions 
# required to reprint the single giant barcode?
# 
# Barcodes at day4_input.txt
##########################################################

barcodes = []
barcode_file = "day4_input.txt"
ANY = "?"

with open(barcode_file) as file:
  for line in file:
    barcodes.append(line.strip())

def trim(barcode):
  start = 0
  end = len(barcode)-1
  while start < len(barcode) and barcode[start] == ANY: start += 1
  while end >= 0 and barcode[end] == ANY: end -= 1
  return barcode[start:end+1] if end>=start else ""

def count_uniques(barcode):
  letters = []
  for c in barcode:
    if c != ANY and c not in letters:
      letters.append(c)
  return len(letters) if len(letters) > 0 else 1 # need at least 1 letter in instruction

def min_inst_len(b):
  l = count_uniques(b) # min length is num unique letters
  while l < len(b):
    valid = True
    for i in range(len(b)):
      if b[i] != ANY:
        for j in range(i, len(b), l):
          if b[j] != b[i] and b[j] != ANY:
            valid = False
            break
      if not valid: break
    if not valid: l += 1
    else: break
  return l

# Part 1
inst_lens = []
for b in barcodes:    
  inst_lens.append(min_inst_len(b))

print(f"Sum of individual barcode instructions: {sum(inst_lens)}")

# Part 2
long_b = ''.join(barcodes)
print(f"Single instruction length for giant barcode: {min_inst_len(long_b)}")
