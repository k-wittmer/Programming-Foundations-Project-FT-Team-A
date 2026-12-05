
# 🎬 Movie Library
### Programming Foundations Project | FT – Team A

A simple Python command-line application to organize, manage, and discover movies.

---

## 📖 About the Project

Keeping track of movies we want to watch, movies we have already seen, and how much we liked them can be difficult.

**Movie Library** solves this problem by providing a simple command-line application that allows users to manage their personal movie collection.

Users can add, edit, delete, search, sort, and rate movies, track their watched status, and receive movie recommendations.

### 🎯 Project Goals

- Build a functional movie management application using Python.
- Apply fundamental programming concepts.
- Practice collaborative software development using GitHub.
- Create an intuitive command-line user experience.

---

## Running the app

Open a terminal in the project folder and start the app with Python 3. It uses only the Python standard library.

```sh
python3 main.py
```

Enter a menu number and follow the prompts. Choose **7** to see the library or **0** to exit. The app saves changes in `data/movies.json` and loads them the next time you open the library.

## Project structure

| File | Purpose |
|---|---|
| `main.py`, `ui.py` | Run the main menu, read menu choices and display movie details. |
| `movies.py` | Load and save the library, assign IDs, and add, select, edit or delete movies. |
| `rate_movies.py`, `watched_status.py` | Update a movie’s rating or watched status. |
| `search_movies.py`, `sort_movies.py` | Search the collection or display it in a chosen order. |
| `recommendations.py`, `random_movie_recommendation.py`, `unwatched_movies.py` | Suggest films by genre, recommend one unwatched film or show the watchlist. |
| `data/movies.json` | Store the list of movies between sessions. |

## ✨ Features

| Feature | Description |
|---------|-------------|
| ➕ Add Movies | Add new movies to the library |
| 🏷️ Categorize | Assign and modify movie genres |
| ⭐ Rate Movies | Rate movies from 1 to 5 |
| ✅ Watched Status | Mark movies as watched or unwatched |
| 🗑️ Delete Movies | Remove movies from the library |
| 📋 Display Library | View all stored movies |
| 🔍 Search Movies | Search by title, genre, or rating |
| 🔃 Sort Movies | Sort by title, genre, or rating |
| ✏️ Edit Movies | Update movie titles and genres |
| 🎲 Random Movie | Get a random unwatched movie |
| 🎯 Genre Suggestion | Get random suggestions by genre |
| 🍿 Watchlist | Display all unwatched movies |

---

## 🗂️ Movie Data Structure

Each movie contains the following information:

| Attribute | Description | Example |
|-----------|-------------|---------|
| ID | Number the app assigns when adding a movie | 2 |
| Title | Name of the movie | Interstellar |
| Genre | Movie category | Science-Fiction |
| Rating | Personal rating (1–5) | 5 |
| Watched | Whether the movie was watched | True |

Enter `0` at the rating prompt to leave a movie unrated.

---

## 👥 Team & Responsibilities

| Team Member | Responsibilities |
|-------------|------------------|
| **Kiran** | Add Movies, Categorize Movies, Genre Suggestions |
| **Ryan** | Delete Movies, Sort Movies, Edit Movies, Display Library |
| **Max** | Search Movies, Random Recommendations, Watchlist, Rate Movies, Watched Status |

Francisco is no longer part of Team A. Ryan took over Display Library. Max took over Rate Movies and Watched Status. All three current members share responsibility for reading and saving the JSON library.

---

# 📋 User Stories & Acceptance Criteria

## 1. ➕ Add Movies
**Responsible:** Kiran

### User Story
> As a user, I want to add movies to the library so that I can watch them later.

### Acceptance Criteria

- [x] Users can add a movie to the library.
- [x] The program guides users through the process.
- [x] A confirmation message is displayed after successful addition.

---

## 2. 🏷️ Categorize Movies
**Responsible:** Kiran

### User Story
> As a user, I want to categorize movies by genre so that I can search for them by genre.

### Acceptance Criteria

- [x] Users can assign a genre to a movie.
- [x] Users can change a genre if an incorrect one was assigned.

---

## 3. ⭐ Rate Movies
**Responsible:** Max

### User Story
> As a user, I want to rate movies so that I can document my preferences.

### Acceptance Criteria

- [x] Users can select an existing movie to rate.
- [x] Ratings must be between 1 and 5.
- [x] Ratings are saved and displayed with the movie.
- [x] Existing ratings can be changed.
- [x] Invalid selections or ratings display an error message.
- [ ] Invalid operations do not modify stored data. With an empty library, rating a movie still triggers a save.

---

## 4. ✅ Mark Movies as Watched
**Responsible:** Max

### User Story
> As a user, I want to mark movies as watched so that I can see which movies I have already watched.

### Acceptance Criteria

- [x] Users can select an existing movie.
- [x] Selected movies can be marked as watched.
- [x] Other movies remain unchanged.
- [x] Watched status is saved and displayed.
- [x] Movies can be marked as unwatched again.
- [x] Invalid selections display an error without changing data.

---

## 5. 🗑️ Delete Movies
**Responsible:** Ryan

### User Story
> As a user, I want to delete movies so that I can clean up my library.

### Acceptance Criteria

- [x] Users can select an existing movie to delete.
- [x] Only the selected movie is removed.
- [x] Other movies remain unchanged.
- [x] Successful deletion displays a confirmation message.
- [x] Empty libraries or invalid selections display an error.
- [x] Invalid operations do not delete any movies.

---

## 6. 📋 Display Movie Library
**Responsible:** Ryan

### User Story
> As a user, I want to display my entire movie library so that I can see all my movies.

### Acceptance Criteria

- [x] Users can display the entire library.
- [x] All stored movies are displayed.
- [x] Each movie shows its title, genre, rating, and watched status.
- [x] Displaying movies does not modify stored data.
- [x] An empty library displays an appropriate message.

---

## 7. 🔍 Search Movies
**Responsible:** Max

### User Story
> As a user, I want to search for movies by title, genre, or rating so that I can quickly find movies matching my preferences.

### Acceptance Criteria

- [x] Users can search by title.
- [x] Users can search by genre.
- [x] Users can search by rating.
- [x] All matching movies are displayed.
- [x] Title searches are case-insensitive.
- [x] Genre searches are case-insensitive.
- [x] A message is displayed if no matching movies are found.

---

## 8. 🔃 Sort Movies
**Responsible:** Ryan

### User Story
> As a user, I want to sort movies by title, genre, or rating so that I can organize and find movies more easily.

### Acceptance Criteria

- [x] Users can sort titles alphabetically (A–Z).
- [x] Users can sort genres alphabetically (A–Z).
- [x] Users can sort ratings from highest to lowest.
- [x] Movies without ratings appear last when sorting by rating.
- [x] Sorted results show title, genre, rating, and watched status.
- [x] Missing ratings are displayed as "Not rated".
- [x] Sorting does not modify movie details.
- [x] Empty libraries display "Your movie library is empty".

---

## 9. ✏️ Edit Movies
**Responsible:** Ryan

### User Story
> As a user, I want to edit a movie's title or genre so that I can correct mistakes without deleting and re-adding the movie.

### Acceptance Criteria

- [x] Users can select an existing movie.
- [x] Users can edit the title or genre.
- [x] Valid changes are reflected in the library.
- [x] Empty or whitespace-only values are rejected.
- [x] Invalid changes preserve the existing values.
- [x] Ratings and watched status remain unchanged.
- [x] Invalid selections display an error message.
- [x] An empty library cannot be edited.

---

## 10. 🎲 Random Movie Recommendation
**Responsible:** Max

### User Story
> As a user, I want to receive a random movie recommendation from my library so that I can decide what to watch without searching manually.

### Acceptance Criteria

- [x] The program randomly selects an unwatched movie.
- [x] The recommended movie's title and genre are displayed.
- [x] Only unwatched movies are eligible.
- [x] A message is displayed if no unwatched movies are available.

---

## 11. 🎯 Movie Suggestions by Genre
**Responsible:** Kiran

### User Story
> As a user, I want to receive movie suggestions based on a genre I provide so that I do not have to search the library manually.

### Acceptance Criteria

- [x] Users can request movie suggestions by genre.
- [x] The program selects up to three different movies at random from the chosen genre.
- [x] The selected movies are displayed to the user.

---

## 12. 🍿 Display Unwatched Movies
**Responsible:** Max

### User Story
> As a user, I want to display all movies I have not watched yet so that I can easily find something new to watch.

### Acceptance Criteria

- [x] Only unwatched movies are displayed.
- [x] Each movie displays its title, genre, and rating.
- [x] A message is displayed if no unwatched movies are available.

---

## 💻 Main Menu

```text
1 - Add Movie
2 - Categorize Movie
3 - Rate Movie
4 - Mark Movie as Watched
5 - Edit Movie
6 - Delete Movie
7 - Display Library
8 - Search Movies
9 - Sort Movies
10 - Random Recommendation
11 - Genre Suggestions
12 - Show Unwatched Movies

0 - Exit
```

---

## 📈 Development Progress

All 12 user stories are implemented and have been tested through the main menu. The [project timeline](Project_Timeline.md) records the final integration and test results.

| Feature | Assigned To | Status |
|---------|-------------|--------|
| Add Movies | Kiran | Implemented |
| Categorize Movies | Kiran | Implemented |
| Rate Movies | Max | Implemented |
| Watched Status | Max | Implemented |
| Delete Movies | Ryan | Implemented |
| Display Library | Ryan | Implemented |
| Search Movies | Max | Implemented |
| Sort Movies | Ryan | Implemented |
| Edit Movies | Ryan | Implemented |
| Random Recommendation | Max | Implemented |
| Genre Suggestions | Kiran | Implemented |
| Display Unwatched Movies | Max | Implemented |

---

## 🎓 Academic Project

**Course:** Programming Foundations

**Project:** Creating a Movie Library

**Team:** FT – Team A

This project was developed as part of the Programming Foundations course to demonstrate fundamental Python programming skills and collaborative software development.

---

<p align="center">
  <strong>🎬 Movie Library — FT Team A</strong>
</p>
