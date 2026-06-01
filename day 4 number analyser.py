count = int(input("how many numbers? "))
numbers = []
for i in range(1, count+1):
    num = int(input(f"enter a number {i}: "))
    if num < 0:
        print("skipping the negative number")
        continue
    elif num == 0:
        print("stopping early - 0 entered")
        break
    numbers.append(num)

print(f"""===== RESULTS =====
Valid numbers : {len(numbers)}
Sum           : {sum(numbers)}
Average       : {sum(numbers) / len(numbers) if numbers else 0}
Largest       : {max(numbers) if numbers else 0}
Smallest      : {min(numbers) if numbers else 0}
===================""")