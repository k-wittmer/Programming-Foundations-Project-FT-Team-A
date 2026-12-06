#Program starting

import ui
import movies
import recommendations
import sort_movies
import rate_movies
import watched_status
import random_movie_recommendation
import unwatched_movies
import search_movies

import json
from pathlib import Path

#Sets/anchors the file path of the movies.json to the script, instead of the local directory.
FILE = Path(__file__).parent / "data" / "movies.json"

#Marks the programm as running.
is_running = True

#Calls the main menu, where the user can initiate the desired action.
while is_running:
    user_operation = ui.main_menu()

    if user_operation == 1: #Function to add a movie.
        movie_library = movies.add_movie()
        movies.save_movie_library(movie_library)


    elif user_operation == 2: #Function to add/change a category.
        movie_library, selected_movie = movies.select_movie()
        new_genre = movies.add_movie_genre()

        for movie in movie_library:
            if movie["ID"] == selected_movie["ID"]:
                movie["genre"] = new_genre

        movies.save_movie_library(movie_library)


    elif user_operation == 3: #Calls the add/change rating feature.
        rate_movies.rate_movie()

    elif user_operation == 4: #Calls the add/change watched status feature.
        watched_status.mark_movie_watched()

    elif user_operation == 5:
        movies.edit_movie()

    elif user_operation == 6:
        movies.delete_movie()

    elif user_operation == 7: 
        movie_library = movies.load_movie_library()
        if not movie_library:
            print("Your movie library is empty")
        else:
            for movie in movie_library:
                ui.display_movie(movie)
            print()    


    elif user_operation == 8: #Calls search movie feature.
        search_movies.search_movies()

    elif user_operation == 9:
        sort_movies.sort_movies()

    elif user_operation == 10: #Calls the display random movie recommendation feature.
        recommended_movie = random_movie_recommendation.recommend_random_movie()
        if recommended_movie:
            print(
                    f'Title: {recommended_movie["title"]} | '
                    f'Genre: {recommended_movie["genre"]} | '
                    f'Rating: {recommended_movie["rating"]}')

    elif user_operation == 11: # Calls the genre suggestion feature.
        recommendations.genre_suggestion()

    elif user_operation == 12: #Calls the display unwatched movies feature.
        unwatched_list = unwatched_movies.get_unwatched_movies()
        for movie in unwatched_list:
            print(
                    f'Title: {movie["title"]} | '
                    f'Genre: {movie["genre"]} | '
                    f'Rating: {movie["rating"]}')

    elif user_operation == 0: #Exits the programm.
        is_running = False
        print("=" * 60 + "\n")
        print("Exiting the programm. Byeeee!")
        print("\n" + "=" * 60 + "\n")