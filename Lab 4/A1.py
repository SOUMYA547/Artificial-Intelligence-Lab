def vacuum_cleaner(environment, location):
    print("Initial Environment Status:")
    print(environment)
    print(f"Vaccum Cleaner is at location: {location}")
    print("-" * 40)

    while environment['A'] == 1 or environment['B'] == 1:
        if environment[location] == 1:
            print(f"Room {location} is dirty. Performing SUCK operation.")
            environment[location] = 0;
            print(f"Room {location} is now Clean.")
        else:
            print(f"Room {location} is already Clean.")

        if environment['A'] == 0 and environment['B'] == 0:
            print("Current Environment Status:", environment)
            print("-" * 40)
            print("All rooms are clean. Goal Achieved!")
            break

        if location == 'A':
            print("Moving Right to Room B")
            location = 'B'
        else:
            print("Moving LEFT to Room A.")
            location = 'A'

        print("Current Environment Status:", environment)
        print("-" * 40)

        environment = {'A': 1, 'B':1}
        initial_location = 'A'

        vacuum_cleaner(environment, initial_location)


        #write a program in DFS and BFS using switch case 