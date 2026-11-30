scores = []

for i in range(1, 6):
    while True:
        score = int(input(f"Enter Score {i}: "))
        if 0 <= score <= 10:
            scores.append(score)
            break
        else:
            print("Invalid score! Enter a score from 0 to 10.")

print(f"Original Scores: {scores}")
backup_scores = scores.copy()
print("Backup successfully created.")

while True:
    choice = int(input("\nEnter your choice: "))

    if choice == 1:
        print(f"Current Scores: {scores}")

    elif choice == 2:
        while True:
            add_score = int(input("Enter score to add: "))
            if 0 <= add_score <= 10:
                scores.append(add_score)
                print(f"Updated Scores: {scores}")
                break
            else:
                print("Invalid score! Enter a score from 0 to 10.")

    elif choice == 3:
        while True:
            insert_score = int(input("Enter score to insert: "))
            if 0 <= insert_score <= 10:
                break
            else:
                print("Invalid score! Enter a score from 0 to 10.")
        while True:
            index = int(input(f"Enter index (0 to {len(scores)}): "))
            if 0 <= index <= len(scores):
                scores.insert(index, insert_score)
                print(f"Updated Scores: {scores}")
                break

    elif choice == 4:
        if not scores:
            print("List is empty. Nothing to remove.")
        else:
            remove_score = int(input("Enter score to remove: "))
            if remove_score in scores:
                scores.remove(remove_score)
                print(f"Updated Scores: {scores}")
            else:
                print("Score not found.")

    elif choice == 5:
        if not scores:
            print("List is empty. Nothing to remove.")
        else:
            last_score = scores.pop()
            print(f"Last Score Removed: {last_score}")
            print(f"Updated Scores: {scores}")

    elif choice == 6:
        if not scores:
            print("List is empty.")
        else:
            search_score = int(input("Enter score to search: "))
            if search_score in scores:
                print(f"Number of Occurrences: {scores.count(search_score)}")
                print(f"First index: {scores.index(search_score)}")
            else:
                print("Score not found.")

    elif choice == 7:
        if not scores:
            print("Cannot generate statistics. The list is empty.")
        else:
            print("===== SCORE STATISTICS =====")
            print(f"Scores: {scores}")
            print(f"Number of Scores: {len(scores)}")
            print(f"Total Score: {sum(scores)}")
            print(f"Average Score: {sum(scores) / len(scores):.2f}")
            print(f"Highest Score: {max(scores)}")
            print(f"Lowest Score: {min(scores)}")

    elif choice == 8:
        if not scores:
            print("List is empty. Nothing to sort.")
        else:
            print("[A] Ascending")
            print("[D] Descending")
            order = input("Enter sorting order: ").strip().upper()
            if order == "A":
                scores.sort()
                print(f"Sorted Scores: {scores}")
            elif order == "D":
                scores.sort(reverse=True)
                print(f"Sorted Scores: {scores}")
            else:
                print("Invalid sorting order!")

    elif choice == 9:
        if not scores:
            print("List is empty. Nothing to reverse.")
        else:
            scores.reverse()
            print(f"Reversed Scores: {scores}")

    elif choice == 10:
        scores.clear()
        print("All scores have been cleared.")
        print(f"Current Scores: {scores}")

    elif choice == 11:
        scores = backup_scores.copy()
        print("Original scores successfully restored.")
        print(f"Current Scores: {scores}")

    elif choice == 12:
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please select a valid option (1-12).")
























