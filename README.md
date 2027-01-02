# Flashcard and Quiz Trainer

**Course:** SE307 Programming with Python . Fall 2026-27

**Topic code:** SE307-02 . **Working as:** Individual

## Members

| Name        | Student no. | GitHub username |
|-------------|-------------|-----------------|
| Fatih Arvas | 220201305   | fatiharvas      |

## What the project does

Flashcard and Quiz Trainer is a terminal quiz program with 10 random questions in each quiz. The questions about Python,
Java and C++ are loaded from a JSON file. Questions answered wrongly are asked more often in later quizzes. The program
also keeps a score history and topic statistics.

## Installation and running

### Colab

Open 'notebooks/project.ipynb' and select Run all.

### Computer

```
git clone https://github.com/fatiharvas/flashcard-quiz-trainer
cd flashcard-quiz-trainer
python -m venv .venv 
.venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

Run the program from the project folder, otherwise it cannot find the data files.

### Tests

The tests cover the following functions:

- `test_check_answer`: Checks whether answers are correctly validated, including case differences, extra spaces and
  equivalent answer formats. It also checks that incorrect answers are rejected.
- `test_build_quiz_list`: Checks whether the quiz contains 10 questions, all question IDs are unique, and up to 5
  previously incorrect questions are included.
- `test_update_wrong_count`: Checks whether wrong answer counts increase up to a maximum of 3 and decrease to a minimum
  of 0 when questions are answered correctly.

To run the tests, use this command in the project folder:

```
python tests.py
```

If all tests pass, the program prints "All tests passed".

## Sample output

![Quiz with a correct and a wrong answer](images/sample_output.png)

## Data

| File                     | Content             | Source                                                                | Licence / terms of use |
|--------------------------|---------------------|-----------------------------------------------------------------------|------------------------|
| `data/questions.json`    | 30 quiz questions   | [Written by me](https://github.com/fatiharvas/flashcard-quiz-trainer) | Educational use        |
| `data/history.json`      | Score history       | Created by the program                                                | –                      |
| `data/wrong_counts.json` | Wrong answer counts | Created by the program                                                | –                      |
| `data/topic_stats.json`  | Topic statistics    | Created by the program                                                | –                      |

The project does not use any real personal data.

## Folder structure

```
main.py            # main menu
questions.py       # loads questions
quiz.py            # quiz logic
history.py         # saves results
tests.py           # function tests
requirements.txt   # no extra packages
data/              # JSON data files
images/            # README screenshots
notebooks/         # Jupyter Notebook for project documentation and demonstration
```

Module dependencies and data files:
![Module dependency diagram](images/diagram.png)

## Contribution

This project was entirely developed by me.

- **Program Implementation:** Developed the main program and its functionality using `main.py`, `questions.py`,
  `quiz.py` and `history.py`.
- **Question Bank:** Created 30 original quiz questions covering Python, Java and C++.
- **Testing:** Designed and implemented automated tests in `tests.py` to verify the main program functions.
- **Documentation:** Prepared the README file and Jupyter Notebook documentation.
- **Diagram and Video:** Created the project diagram and recorded the project demonstration video.

## Limitations

- **Terminal Only:** The application runs only in the terminal and does not have a graphical user interface.
- **Single User:** The program supports only one user and does not provide separate user accounts.
- **Answer Matching:** Answers must closely match the expected answer. Synonyms and alternative expressions may not be
  accepted.
- **Limited Content and Statistics:** The question bank contains 30 questions across three programming languages.
  Statistics accumulate over time and cannot currently be reset through the program.

## External Code / Libraries / AI

| Type          | Description                                                                                                               |
|---------------|---------------------------------------------------------------------------------------------------------------------------|
| External Code | None                                                                                                                      |
| Libraries     | Only Python standard library                                                                                              |
| AI            | All Python code was written by me. AI (Claude) helped with planning, code review and some docstrings and commit messages. |

## Report and Video

- Report: The report consists of this README and `notebooks/project.ipynb`. 
- Video: [Project Demonstration Video](https://drive.google.com/file/d/1DNKDF3ISg18kGg-D7pOz7Zl6vled79ks/view?usp=sharing)
