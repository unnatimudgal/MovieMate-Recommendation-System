# MovieMate - Movie Recommendation System

movies = {
    "Action": [
        ("Avengers: Endgame", "Superheroes save the universe."),
        ("Spider-Man: No Way Home", "A superhero adventure."),
        ("Mission Impossible", "An exciting spy adventure.")
    ],

    "Comedy": [
        ("Home Alone", "A boy protects his home."),
        ("The Mask", "A comedy about a magical mask."),
        ("Jumanji", "A fun adventure game.")
    ],

    "Romance": [
        ("Titanic", "A romantic story set aboard a ship."),
        ("The Notebook", "A story about love and memories."),
        ("La La Land", "A musical romantic drama.")
    ],

    "Sci-Fi": [
        ("Interstellar", "An adventure through space."),
        ("The Martian", "An astronaut tries to survive on Mars."),
        ("Avatar", "An adventure on another planet.")
    ],

    "Animation": [
        ("Frozen", "Two sisters discover the power of love."),
        ("Toy Story", "Toys come alive when humans are away."),
        ("Finding Nemo", "A father searches for his son.")
    ]
}


def welcome():
    print("\n================================")
    print("          MOVIEMATE")
    print("   Movie Recommendation System")
    print("================================")


def show_genres():
    print("\nAVAILABLE GENRES")

    for genre in movies:
        print("-", genre)


def recommend_movies():
    show_genres()

    genre = input("\nEnter your favourite genre: ").strip().title()

    if genre in movies:
        print("\nRecommended Movies for You:")

        for name, description in movies[genre]:
            print("\nMovie:", name)
            print("Description:", description)

    else:
        print("\nSorry! Genre not available.")
        print("Please select a genre from the list.")


def main():
    welcome()

    while True:
        print("\nMAIN MENU")
        print("1. Get Movie Recommendations")
        print("2. Show Available Genres")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            recommend_movies()

        elif choice == "2":
            show_genres()

        elif choice == "3":
            print("\nThank you for using MovieMate!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()