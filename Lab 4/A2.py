# Vacuum Cleaner Problem - Simple Reflex Agent
# 0 = Clean, 1 = Dirty

environment = {'A': 1, 'B': 1}
location = 'A'

print("Initial Environment Status:")
print(environment)
print("Vacuum Cleaner is at location:", location)
print("----------------------------------------")

# Clean Room A
if environment[location] == 1:
    print("Room", location, "is Dirty. Performing SUCK operation.")
    environment[location] = 0
    print("Room", location, "is now Clean.")

print("Moving RIGHT to Room B.")
location = 'B'
print("Current Environment Status:", environment)
print("----------------------------------------")

# Clean Room B
if environment[location] == 1:
    print("Room", location, "is Dirty. Performing SUCK operation.")
    environment[location] = 0
    print("Room", location, "is now Clean.")

print("Moving LEFT to Room A.")
location = 'A'
print("Current Environment Status:", environment)
print("----------------------------------------")

print("All rooms are clean. Goal achieved!")
