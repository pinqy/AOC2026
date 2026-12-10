##########################################################
# Part 1
# what is the sum of every number reachable 
# in at most three button presses?
#
# Part 2
# What is the sum of every number reachable 
# in any number of button presses?
# 
# Buttons at day5_input.txt
##########################################################

buttons_file = "day5_input.txt"
buttons_str = ""

with open(buttons_file) as f:
  buttons_str = f.readline().strip()

buttons = [b[1:-1] for b in buttons_str.split(' ')]

def perform_op(num, op):
  if op == 'oct':
    return int(oct(num)[2:])
  elif op == 'bksp':
    return int(num/10)
  elif '->' in op:
    switch = op.split('->')
    num = str(num)
    ret = []
    for i in range(len(num)):
      if num[i] == switch[0]: ret.append(switch[1])
      else: ret.append(num[i])
    return int(''.join(ret))
  elif '/' in op:
    return int(num/int(op[1:]))
  elif '*' in op:
    return num*int(op[1:])
  else:
    return int(str(num) + op)

# Part 2
reachable = [n for n in [perform_op(0, op) for op in buttons] if n > 0]
new = reachable.copy()
cycles = 1
while len(new) > 0:
  new2 = []
  for num in new:
    for op in buttons:
      n = perform_op(num, op)
      if n not in reachable and n not in new2 and n < 10000:
        new2.append(n)
        reachable.append(n)
  new = new2
  cycles += 1
  if cycles == 3:
    # Part 1
    print(f"Sum of unique 3 button results: {sum(reachable)}")

# Part 2
print(f"Sum of all possible button results: {sum(reachable)}")