
### User Story
# As a user, I want to search for movies by title, genre, or rating so that I can quickly find movies matching my preferences.

### Acceptance Criteria
# Users can search by title.
# Users can search by genre.
# Users can search by rating.
# All matching movies are displayed.
# Title searches are case-insensitive.
# Genre searches are case-insensitive.
# A message is displayed if no matching movies are found.

#stuff to work on: strip() to improve usability, make it so that user can select one rather than all function running back2back 
#give a list or range to choose from before input, maybe loop that wrong ans doesn't make user start from beginning
#fix bug when typing text to rating input it gives a valueError

import json
from pathlib import Path

#Sets/anchors the file path of the movies.json to the script, instead of the local directory.
FILE = Path(__file__).parent / "data" / "movies.json"

import movies
import ui

def search_by_genre(movie_library, genre):
    results = []

    for movie in movie_library:
        if movie["genre"].lower() == genre.lower():
            results.append(movie)

    return results


def search_by_rating(movie_library, rating):
    results = []

    for movie in movie_library:
        if movie["rating"] == rating:
            results.append(movie)
    
    return results


def search_by_title(movie_library, title):
    results = []

    for movie in movie_library:
        if title.lower() in movie["title"].lower():
            results.append(movie)
    return results


def search_movies():
    movie_library = movies.load_movie_library()
    while True:
        print("Select the number of operation that you want to do:")
        print("1 - Search by title")
        print("2 - Search by genre")
        print("3 - Search by rating")
        print("0 - Return to main menu")

        choice = input("Enter the number of operation that you want to do: ").strip()

        if choice == "0":
            return

        elif choice == "1":
            selected_title = input("Enter a title: ")
            results = search_by_title(movie_library, selected_title)

            if not results:
                print("No movies in selected title")
            else:
                for movie in results:
                    print(
                                f'Title: {movie["title"]} | '
                                f'Genre: {movie["genre"]} | '
                                f'Rating: {movie["rating"]}')

        elif choice == "2":
            genre_number = ui.movie_genres()
            selected_genre = ui.dict_movie_genre[genre_number]
            results = search_by_genre(movie_library, selected_genre)

            if not results:
                print("No movies in selected genre")
            else:
                for movie in results:
                    print(
                f'Title: {movie["title"]} | '
                f'Genre: {movie["genre"]} | '
                f'Rating: {movie["rating"]}')

        elif choice == "3":
            while True:
                selected_rating = (input("Enter a rating from 1-5: ")).strip()
                try:
                    selected_rating = int(selected_rating)
                except ValueError:
                    print("Invalid input. Rating has to be from 1-5")
                else:
                    if selected_rating in range(1,6):
                        break
                    else:
                        print("Invalid input. Rating has to be from 1-5")

            results = search_by_rating(movie_library, selected_rating)

            if not results:
                print("No movies in selected rating")
            else:
                for movie in results:
                    print(
                            f'Title: {movie["title"]} | '
                            f'Genre: {movie["genre"]} | '
                            f'Rating: {movie["rating"]}')

        else:
            print("Invalid input. Choose the from 1-3 or select 0 to return to main menu.")           


#testing the function
if __name__ == "__main__":
    search_movies()