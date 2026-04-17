import re

animalStr = "Cat rat mat fat pat"

allAnimals = re.findall("[cmrfp]at", animalStr)

for i in allAnimals:
    print(i)

print()

animalStr = "Cat rat mat fat pat"

allAnimals = re.findall("[c-mC-M]at", animalStr)

for i in allAnimals:
    print(i)

print()

animalStr = "Cat rat mat fat pat"

allAnimals = re.findall("[^Cr]at", animalStr)

for i in allAnimals:
    print(i)