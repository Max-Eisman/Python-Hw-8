# Homework 8

## Due: Apr. 3, 2026 at 11:59pm ET

This homework asks you to work through a small text-analysis pipeline and then
practice the basics of Python classes and objects.

# Goals

In this assignment you will:

* Count and compare character n-grams in real text files
* Build a document-word matrix and compute TF-IDF scores
* Find distinctive n-grams in lecture transcripts
* Define a simple Python class with instance variables, class variables, and special methods

# Background

## N-grams

In this week's lecture we discussed n-grams: a way of breaking up text into smaller chunks to analyze their distribution. n-grams are defined over either words in a sentence or over the characters in a sentence. In this homework, we will use characters.

It is common to pad strings with dummy characters such as `_` to produce more useful n-grams. For example, the word `sentence` can be padded as `__sentence__` before building 3-grams. This helps capture how strings begin and end.

Different languages have different n-gram distributions. In this homework, you will use the top n-grams in several language files to identify the language of a "mystery" text.

## TF-IDF

We also discussed TF-IDF as a way to find the most distinctive terms in a document collection. In this homework, you will compute TF-IDF scores for character n-grams in lecture transcript files and then use those scores to find the most distinctive n-grams in each file.

## NLTK

NLTK is the Natural Language Toolkit, a Python library with many common text-processing tools. In Problem 1, the provided `read_and_clean_doc` function uses NLTK's English stopword list to remove common words such as `"the"`, `"is"`, and `"and"` before building n-grams.

This means that, in addition to installing the `nltk` package, you also need to download the `stopwords` corpus for the same Python environment you will use to run `hw8_1.py`.  See the detailed instructions for Problem 1 setup.

## Classes and Objects

Python is an object-oriented language. A class describes what an object stores and what it can do. An object is one instance of that class.

In lecture, we saw examples with:

* instance variables such as `self.y`
* class variables shared across all objects
* methods that use `self`
* special methods such as `__str__`, `__len__`, and `__add__`

In Problem 2, you will build a small class that stores short text snippets and practice these ideas directly.

# Instructions

## 0) Set up your repository for this homework

The repository should contain:

1. This README
2. Two starter files: `hw8_1.py` and `hw8_2.py`
3. A directory `ngrams/` with language text files
4. A directory `lecs/` with lecture transcript text files

### NLTK setup for Problem 1

Before working on Problem 1, run these commands in a terminal:

```bash
python -m pip install --user nltk
python -c "import nltk; nltk.download('stopwords')"
```

If your machine uses `python3` instead of `python`, use `python3` in both commands.

It is important to use the same Python interpreter that you will later use to run `hw8_1.py`. Otherwise, you may install `nltk` in one environment and run your homework in a different one.

If you prefer to do the download inside a Python session, you can also run:

```python
import nltk
nltk.download("stopwords")
```

You can test your setup with:

```bash
python -c "from nltk.corpus import stopwords; print(len(stopwords.words('english')))"
```

If everything is configured correctly, this should print a number such as `198`.

If you see an error saying that the `stopwords` resource was not found, rerun the download command above using the same Python interpreter you use for the homework.

## 1) Homework Problem 1: NLP Workflow (50 points)

In this problem, you will complete one text-analysis pipeline in `hw8_1.py`.

### Step 1: Build n-gram counts and top-N rankings

The helper functions `remove_punc`, `get_formatted_text`, `get_ngrams`, and `read_and_clean_doc` have already been written for you.

You should complete:

* `get_dict`
* `top_N_common`

`get_dict(filename, n)` should return a dictionary whose keys are n-grams and whose values are their counts in the file.

`top_N_common(filename, N, n, threshold=0)` should return a dictionary with the top `N` most common n-grams in decreasing count order. If two n-grams have the same count, sort them alphabetically.

The optional `threshold` argument means that only n-grams with count at least `threshold` should be considered.

For example:

```python
>>> top_N_common('ngrams/english.txt', 20, 4)
{' the': 126, 'the ': 119, ' and': 106, 'and ': 106, ' of ': 89, 'tion': 88, ' to ': 84, 'atio': 61, 'ion ': 58, ' rig': 54, 'ight': 54, 'righ': 54, 'one ': 43, ' in ': 42, 'all ': 39, 'e ri': 36, 'very': 35, 'ght ': 34, 's th': 34, 't to': 34}
```

```python
>>> top_N_common('ngrams/english.txt', 20, 4, threshold=50)
{' the': 126, 'the ': 119, ' and': 106, 'and ': 106, ' of ': 89, 'tion': 88, ' to ': 84, 'atio': 61, 'ion ': 58, ' rig': 54, 'ight': 54, 'righ': 54}
```

### Step 2: Identify the mystery language

Now complete `compare_langs(test_file, lang_files, N, n=3)`.

This function should:

1. find the top `N` n-grams in the mystery file
2. find the top `N` n-grams in each candidate language file
3. compare those sets of n-grams
4. return the filepath of the language file with the largest overlap

You may find Python sets and the `intersection()` method helpful here.

After completing this step, running:

```python
>>> compare_langs('ngrams/mystery.txt', path_list, 20, 3)
```

should identify the mystery text as German.

### Step 3: Build a document-word matrix and TF-IDF matrix

Next, complete:

* `build_doc_word_matrix`
* `build_tfidf_matrix`

The provided `read_and_clean_doc` helper already reads one lecture transcript, removes punctuation, makes all text lowercase, removes common stopwords, and removes spaces.

`build_doc_word_matrix(doclist, n)` should:

* clean each file in `doclist`
* collect all n-grams that appear across the cleaned files
* sort those n-grams alphabetically
* build a matrix whose rows are documents and whose columns are n-grams

`build_tfidf_matrix(docword)` should convert that count matrix into a TF-IDF matrix with the same shape.

After completing these functions, running `hw8_1.py` should include output like:

```python
*** Testing build_doc_word_matrix ***
(2, 3413)
3413
[ 1.  1.  2.  2.  1. 16.  0.  0.  1.  1.]
['0038', '0098', '00mb', '00me', '0138', '0211', '02co', '02fa', '02pa', '0380']
[0. 0. 0. 0. 0. 2. 1. 1. 2. 0.]

*** Testing build_tfidf_matrix ***
(2, 3413)
[7.46417049e-05 7.46417049e-05 1.49283410e-04 1.49283410e-04
 7.46417049e-05 0.00000000e+00 0.00000000e+00 0.00000000e+00
 0.00000000e+00 7.46417049e-05]
[0.       0.       0.       0.       0.       0.       0.000118
 0.000118 0.       0.      ]
```

### Step 4: Find the most distinctive n-grams

Finally, complete `find_distinctive_ngrams(docword, ngramlist, doclist)`.

This function should return a dictionary where:

* each key is a filepath from `doclist`
* each value is a list of the top 3 n-grams with the highest TF-IDF scores for that file

If two n-grams have the same TF-IDF score, sort those tied n-grams alphabetically.

After completing this function, you should see output like:

```python
*** Testing find_distinctive_ngrams ***
{'lecs/1_vidText.txt': ['econ', 'seco', 'pers'], 'lecs/2_vidText.txt': ['uter', 'oint', 'oute']}
```

On some systems, the filepaths may use `\\` instead of `/`. That is okay.

Submit your completed `hw8_1.py`.

## 2) Homework Problem 2: TextTracker Class (50 points)

In this problem, you will practice basic Python OOP by building a small class in `hw8_2.py`.

Imagine that you want to keep track of short text snippets under one topic. Each `TextTracker` object will store:

* one topic name
* a list of snippet strings

### Step 1: Define the class variable and constructor

Create the `TextTracker` class so that:

* the class variable `tracker_count` starts at `0`
* `__init__(self, topic)` stores the topic name in `self.topic`
* `__init__(self, topic)` creates an empty list in `self.snippets`
* each time a new `TextTracker` object is created, `TextTracker.tracker_count` increases by 1

### Step 2: Add snippets and count words

Complete:

* `add_snippet(self, snippet)`
* `get_total_words(self)`

`add_snippet` should add one string to this object's `snippets` list.

`get_total_words` should count the total number of words across all stored snippets, using spaces to separate words.

### Step 3: Override `__len__` and `__str__`

Complete:

* `__len__(self)`
* `__str__(self)`

`len(tracker)` should return the number of snippets stored in that object.

`print(tracker)` should use the exact format:

```python
"{topic}: {len(self)} snippets, {self.get_total_words()} words"
```

### Step 4: Override `__add__`

Complete `__add__(self, snippet)`.

This method should:

* create a new `TextTracker` object with the same topic
* copy over the current object's snippet list
* add one new snippet to the new object
* return the new object

The original object should not change.

For example:

```python
>>> tracker = TextTracker("Lecture 8")
>>> print(tracker)
Lecture 8: 0 snippets, 0 words
>>> tracker.add_snippet("python classes")
>>> tracker.add_snippet("special methods")
>>> len(tracker)
2
>>> tracker.get_total_words()
4
>>> print(tracker)
Lecture 8: 2 snippets, 4 words
>>> new_tracker = tracker + "build objects"
>>> print(tracker)
Lecture 8: 2 snippets, 4 words
>>> print(new_tracker)
Lecture 8: 3 snippets, 6 words
>>> TextTracker.tracker_count
2
>>> tracker.topic = "Lecture 8 Review"
>>> print(tracker)
Lecture 8 Review: 2 snippets, 4 words
```

Submit your completed `hw8_2.py`.

# What you need to submit

Submit both of the following files on Gradescope:

1. `hw8_1.py`
2. `hw8_2.py`

# Submitting your code

The autograder will run basic functionality checks on both files. Problem 1 and 2 will include two published sanity checks worth 0 points and additional hidden tests for grading, so make sure to test your code carefully before your final submission.
