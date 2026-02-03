# list
# 8
roy1 = ["3", "6", "0"]
roy2 = ["4", "3", "9"]

royxat = set(roy1 + roy2)
royxat = list(royxat)
print(royxat)

# 9
royxat = ['3', '6', '0', '9', '4']
juft = []
toq = []

for i in range(len(royxat)):
    if i % 2 == 0:
        juft.append(royxat[i])
    else:
        toq.append(royxat[i])

# 10
royxat = [1, 1, 2, 2, 2, 3, 1]

natija = []
joriy = royxat[0]
soni = 1

for i in range(1, len(royxat)):
    if royxat[i] == joriy:
        soni += 1
    else:
        natija.append((joriy, soni))
        joriy = royxat[i]
        soni = 1

natija.append((joriy, soni))
print(natija)

# 11
royxat = [2, 9, 0, 4, 7]

maxi = max(royxat)
mini = min(royxat)
royxat.remove(maxi)
royxat.remove(mini)

farq = maxi - mini
print(farq)

# 12
royxat = [-3, 5, 0, -1, 4]

natija = []
for x in royxat:
    if x > 0:
        natija.append(-x)
    elif x < 0:
        natija.append(-x)
    else:
        natija.append(0)

print(natija)

# 13
roy = [1, 2, 3, 4, 5, 6, 7]

hajm = 3
natija = []
for i in range(0, len(roy), hajm):
    natija.append(roy[i:i + hajm])

print(natija)
