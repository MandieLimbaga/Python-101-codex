# Write code below 💖

pesos = int(input('How many Pesos money left on your pocket? '))
soles = int(input('How many Soles money left on your pocket? '))
reals = int(input('How many Reals money left on your pocket? '))

def sum(p, s, r):
  sum = p*0.00027 + s*0.30 + r*0.19
  return sum

print(sum(pesos, soles, reals))