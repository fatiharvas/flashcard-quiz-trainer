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

To run the tests, use this command in the project folder:

```
python tests.py
```

If all tests pass, the program prints "All tests passed".

## Sample output

![Quiz with a correct and a wrong answer](images/sample_output.png)

## Data

| File | Content | Source | Licence / terms of use |
|---|---|---|---|
| `data/questions.json` | 30 quiz questions | [Written by me](https://github.com/fatiharvas/flashcard-quiz-trainer) | Educational use |
| `data/history.json` | Score history | Created by the program | – |
| `data/wrong_counts.json` | Wrong answer counts | Created by the program | – |
| `data/topic_stats.json` | Topic statistics | Created by the program | – |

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

## External Code / Libraries / AI

| Type | Description |
|---|---|
| External Code | None |
| Libraries | Only Python standard library |
| AI | All Python code was written by me. AI (Claude) helped with planning, code review and some docstrings and commit messages. |

## Report and Video

- Report: The report consists of this README and `notebooks/project.ipynb`.
- Video: To be added later.
