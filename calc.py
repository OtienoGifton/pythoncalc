def sum_of_list():
    numbers = input("Enter integers separated by spaces: ")
    numbers_list = [int(x) for x in numbers.split()]
    print("Your numbers:", numbers_list)
    print("Sum of numbers:", sum(numbers_list))


def favorite_books():
    books = ("1984", "Sapiens", "Clean Code", "The Alchemist", "Atomic Habits")
    print("Favorite books:")
    for book in books:
        print(book)


def person_info():
    person = {}
    person["name"] = input("Enter your name: ")
    person["age"] = int(input("Enter your age: "))
    person["favorite_color"] = input("Enter your favorite color: ")
    print("Person info:", person)


def common_set_elements():
    set1 = set(map(int, input("Enter integers for set 1 (space separated): ").split()))
    set2 = set(map(int, input("Enter integers for set 2 (space separated): ").split()))
    print("Set 1:", set1)
    print("Set 2:", set2)
    print("Common elements:", set1 & set2)


def odd_length_words():
    words = ["apple", "banana", "grape", "mango", "kiwi", "strawberry"]
    odd_words = [word for word in words if len(word) % 2 != 0]
    print("Original words:", words)
    print("Odd length words:", odd_words)


def main():
    while True:
        print("\nChoose a task:")
        print("1. Create list of integers and compute sum")
        print("2. Print favorite books from a tuple")
        print("3. Store person info in a dictionary")
        print("4. Find common elements in two sets")
        print("5. Create list of words with odd number of characters")
        print("6. Exit")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            sum_of_list()
        elif choice == "2":
            favorite_books()
        elif choice == "3":
            person_info()
        elif choice == "4":
            common_set_elements()
        elif choice == "5":
            odd_length_words()
        elif choice == "6":
            print("Exiting program.")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main()
