num_runners = int(input("Enter the number of runners: "))

runners = []

for i in range(num_runners):
    print("\nRunner", i + 1)

    name = input("Enter runner's name: ")
    time = float(input("Enter time taken (in minutes): "))

    runners.append([name, time])

# Sort runners by time (fastest first)
runners.sort(key=lambda x: x[1])

print("\n--- RESULTS ---")
print("Position\tName\t\tTime (min)")

for position in range(len(runners)):
    print(position + 1, "\t\t", runners[position][0], "\t\t", runners[position][1])