import heapq

def grade_sheets_combiner(sheets):
    
    heapq.heapify(sheets)

    total_cost = 0
    merge_steps = []

    print("\nMerge Process:")
    
    while len(sheets) > 1:
       
        first = heapq.heappop(sheets)
        second = heapq.heappop(sheets)

       
        cost = first + second
        total_cost += cost

        merge_steps.append((first, second, cost))

        print(f"Merge {first} + {second} = {cost}")

        
        heapq.heappush(sheets, cost)

    print("\nTotal Merge Cost:", total_cost)

    return total_cost


def main():
    print("===== Grade Sheets Combiner =====")

    sheets = list(map(int, input(
        "Enter sheet sizes separated by spaces: "
    ).split()))

    if len(sheets) < 2 or any(x <= 0 for x in sheets):
        print("Please enter at least two positive sizes.")
        return

    grade_sheets_combiner(sheets)


if __name__ == "__main__":
    main()