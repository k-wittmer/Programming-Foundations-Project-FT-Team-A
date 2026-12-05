
# 🎬 Movie Library — Project Roadmap
**Programming Foundations | FT Team A | Autumn 2026**

> 🚨 **Final Deadline: December 6, 2026 — 23:55**

## 📅 Timeline & Milestones

| Period | Milestone | Outcome |
|---|---|---|
| September–October | Setup and planning | The team created the repository, defined the 12 user stories and acceptance criteria, and agreed on the JSON movie format. |
| Late October–November | Feature development | The team built the movie functions and added file storage, input validation and test data. |
| December 3–4 | Menu integration | Max connected ratings, watched status, search, the watchlist and random recommendations to the main menu. |
| December 5 | Final user story | Ryan connected Display Library to menu option 7, completing all 12 menu features. |
| December 5 | Verification | All 12 user stories were tested through the main menu. The live demo sequence also ran successfully, including a restart to check saved changes. |
| December 6 | Submission | Final presentation PDF with the public GitHub link due at 23:55. |

## 👥 Final Team Responsibilities

Francisco is no longer part of Team A. Ryan took over the library display, and Max took over ratings and watched status.

| Member | Implemented user stories | Total |
|---|---|---:|
| **Kiran** | Add movies, categorize movies, suggest movies by genre | 3 |
| **Ryan** | Delete movies, sort movies, edit movies, display the full library | 4 |
| **Max** | Search movies, recommend a random unwatched movie, show the watchlist, rate movies, update watched status | 5 |

Reading and saving the JSON library was a shared responsibility.

## ✅ Project Checklist

- [x] Implement all 12 user stories and connect them to the main menu.
- [x] Save movie data in JSON and verify that changes survive a restart.
- [x] Test the menu with valid input, invalid input and an empty library.
- [x] Update the README with the final team, menu, project structure and run instructions.
- [x] Prepare the 15-minute presentation and test the live demonstration.

### Findings from the final check

- Categorizing or rating a movie in an empty library still prompts for input and saves the empty list.
- A malformed JSON file interrupts loading. If saving fails during an edit or deletion, the app still prints a confirmation.
- The duplicate-title check can miss an existing title with different capitalization. Some views show literal asterisks around an unrated movie’s rating.

### Presentation and submission

- [ ] Rehearse the presentation and individual Q&A as a team.
- [ ] Export the final presentation as a PDF and check that its visible link opens the public repository.
- [ ] Submit the PDF by **December 6, 2026 at 23:55**.

---

## 🔄 GitHub Workflow

`Issue → Branch → Code → Test → Pull Request → Review → Merge`

**Rules:**
- Commit regularly using your own GitHub account.
- Keep `main` stable.
- Review code before merging.
- Update checkboxes after completing tasks.

---

**🎯 Goal:** A fully functional, tested Python movie library with equal team contributions.

**🏁 Official Submission: December 6, 2026 — 23:55**
