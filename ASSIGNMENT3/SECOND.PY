"""A movie rating system is a way of evaluating and scoring films based on various criteria,
often to help audiences determine the quality or suitability of a movie. There are several types
of movie rating systems in use today, ranging from simple star-based systems to more complex
scoring methods. As a python developer You need to build a simple system that stores movie
ratings (Star Rating System (1–5 stars)). Each movie's title will be the key, and its rating
will be the value (Star Rating System (1–5 stars)). Following are the requirements of the
system given below:
Requirements:
• Store Movie Ratings: Create a dictionary where the key is the movie title, and the
value is the movie's rating (Star Rating System (1–5 stars)).
o Example: {'Inception': 9, 'Avatar': 8, 'Titanic': 7}
• Add a New Movie: Write a function to add a new movie with its title and rating.
• Update Movie Rating: Implement a function that allows the user to update the rating
of a movie.
• Delete a Movie: Write a function to delete a movie from the system.
• Find the Highest Rated Movie: Write a function to find the highest-rated movie.
• Average Rating: Implement a function to calculate the average rating of all movies."""
movie = {"interstellar": 9.9, "matrix": 9.4, "avatar": 9.9, "titanic": 8.7}

def add_movie(key, value):
    movie[key] = value
    print("NEW MOVIE LIST:", movie)

def update_movie(key, value):
    if key in movie:
        movie[key] = value
        print("UPDATED MOVIE LIST:", movie)
    else:
        print("MOVIE NOT FOUND")

def delete_movie(key):
    if key in movie:
        del movie[key]
        print("NEW MOVIE LIST:", movie)
    else:
        print("MOVIE NOT FOUND")

def highest_rated_movie():
    if movie:
        max_rating = 0
        for rating in movie.values():
            if rating > max_rating:
                max_rating = rating
        
        highest_movies = []
        for title, rating in movie.items():
            if rating == max_rating:
                highest_movies.append(title)
        
        if len(highest_movies) == 1:
            print(f"HIGHEST RATED MOVIE: {highest_movies[0].title()} with rating {max_rating}")
        else:
            print(f"HIGHEST RATED MOVIES (tied with rating {max_rating}):")
            for movie_title in highest_movies:
                print(f"  - {movie_title.title()}")
    else:
        print("NO MOVIES IN THE LIST")


def average_rating():
    if movie:
        avg = sum(movie.values()) / len(movie)
        print(f"AVERAGE RATING OF ALL MOVIES: {avg:.2f}")
    else:
        print("NO MOVIES IN THE LIST")

def display_all_movies():
    if movie:
        print("\n--- ALL MOVIES ---")
        for title, rating in movie.items():
            print(f"{title.title()}: {rating}")
    else:
        print("NO MOVIES IN THE LIST")

def main():
    while True:
        print("\n" + "="*50)
        print("         MOVIE RATING MANAGEMENT SYSTEM")
        print("="*50)
        print("1. Add Movie")
        print("2. Update Movie Rating")
        print("3. Delete Movie")
        print("4. Display All Movies")
        print("5. Highest Rated Movie")
        print("6. Average Rating")
        print("7. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-7): ")
        
        if choice == '1':
            title = input("Enter movie title: ").lower()
            try:
                rating = float(input("Enter movie rating (0-10): "))
                if 0 <= rating <= 10:
                    add_movie(title, rating)
                else:
                    print("Rating must be between 0 and 10")
            except ValueError:
                print("Invalid rating! Please enter a number.")
        
        elif choice == '2':
            title = input("Enter movie title to update: ").lower()
            try:
                rating = float(input("Enter new rating (0-10): "))
                if 0 <= rating <= 10:
                    update_movie(title, rating)
                else:
                    print("Rating must be between 0 and 10")
            except ValueError:
                print("Invalid rating! Please enter a number.")
        
        elif choice == '3':
            title = input("Enter movie title to delete: ").lower()
            delete_movie(title)
        
        elif choice == '4':
            display_all_movies()
        
        elif choice == '5':
            highest_rated_movie()
        
        elif choice == '6':
            average_rating()
        
        elif choice == '7':
            print("\nThank you for using Movie Rating Management System!")
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice! Please enter a number between 1 and 7.")
main()