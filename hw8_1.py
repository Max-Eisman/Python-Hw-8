import numpy as np
import re
from nltk.corpus import stopwords


def remove_punc(words):
    """
    Remove punctuation from one string.

    Arguments:
        words: string, which may contain punctuation
    Returns:
        string with punctuation removed
    """
    return re.sub(r"[^\w ]", "", words)


def get_formatted_text(filename):
    """
    Read a text file line by line and pad each line with underscores.

    Arguments:
        filename: string, the name of the file to be read
    Returns:
        lines: list of strings, with each line stripped, lowercased, and padded
    """
    with open(filename, "r", encoding="utf-8") as f:
        lines = f.readlines()

    return ["__" + line.strip().lower() + "__" for line in lines]


def get_ngrams(line, n):
    """
    Build a list of character n-grams from one string.

    Arguments:
        line: string
        n: int, n-gram length
    Returns:
        ngrams: list of strings
    """
    ngrams = []

    for start in range(len(line) - n + 1):
        ngrams.append(line[start : start + n])

    return ngrams


def read_and_clean_doc(doc):
    """
    Read one lecture transcript and clean it for n-gram analysis.

    The cleaning steps are already provided:
    1. remove punctuation
    2. make everything lowercase
    3. remove common stopwords
    4. remove spaces by joining the remaining tokens together
    """
    with open(doc, "r", encoding="utf-8") as f:
        all_str = f.read()

    all_rm_punc = remove_punc(all_str)
    all_lower = all_rm_punc.lower()
    tokens = all_lower.split(" ")
    filtered_tokens = [tok for tok in tokens if tok not in stopwords.words("english")]

    return "".join(filtered_tokens)


def get_dict(filename, n):
    """
    Arguments:
        filename: string, the filename to create an n-gram dictionary for
        n: int, the length of each n-gram
    Returns:
        ngram_dict: dictionary mapping each n-gram to its frequency
    """
    # TODO: complete the function
    ngram_dict = {}

    # Hint:
    # 1. get all formatted lines from the file
    # 2. turn each line into n-grams
    # 3. update the count for each n-gram

    return ngram_dict


def top_N_common(filename, N, n, threshold=0):
    """
    Arguments:
        filename: string
        N: int, number of top n-grams to return
        n: int, n-gram length
        threshold: int, only keep n-grams whose count is at least threshold
    Returns:
        top_n_grams: dictionary containing the top N n-grams in decreasing count order

    Note:
        If two n-grams have the same count, sort them alphabetically.
    """
    # TODO: complete the function
    top_n_grams = None

    # Hint:
    # 1. build the n-gram dictionary with get_dict
    # 2. filter out entries below threshold
    # 3. sort by count descending, then key ascending
    # 4. keep only the first N items

    return top_n_grams


def compare_langs(test_file, lang_files, N, n=3):
    """
    Arguments:
        test_file: string, filepath of the mystery language file
        lang_files: list of strings, candidate language files
        N: int, number of top n-grams to compare
        n: int, n-gram length
    Returns:
        lang_match: string, the filepath with the largest top-N overlap
    """
    # TODO: complete the function
    lang_match = ""

    # Hint:
    # 1. convert the top N n-grams from the mystery file into a set
    # 2. compare that set to the top N n-grams from each language file
    # 3. return the filepath with the largest intersection

    return lang_match


def build_doc_word_matrix(doclist, n):
    """
    Arguments:
        doclist: list of strings, document filepaths
        n: int, n-gram length
    Returns:
        docword: 2D numpy array with one row per document and one column per n-gram
        ngramlist: alphabetically sorted list of all n-grams that appear in the cleaned docs
    """
    # TODO: complete the function
    docword, ngramlist = None, None

    # Hint:
    # 1. clean each document with read_and_clean_doc
    # 2. collect all unique n-grams across the cleaned documents
    # 3. sort the n-grams alphabetically
    # 4. count how often each n-gram appears in each document

    return docword, ngramlist


def build_tfidf_matrix(docword):
    """
    Arguments:
        docword: 2D numpy array returned by build_doc_word_matrix
    Returns:
        tfidf: 2D numpy array with the TF-IDF score for each document and n-gram

    Hint:
        term frequency = count in the row / row sum
        inverse document frequency = log10(number of docs / docs containing the n-gram)
    """
    # TODO: complete the function
    tfidf = None

    return tfidf


def find_distinctive_ngrams(docword, ngramlist, doclist):
    """
    Arguments:
        docword: 2D numpy array returned by build_doc_word_matrix
        ngramlist: list of strings, one n-gram per column
        doclist: list of strings, one filepath per row
    Returns:
        distinctive_words: dictionary mapping each filepath to its top 3 TF-IDF n-grams
    """
    # TODO: complete the function
    distinctive_words = {}

    # Hint:
    # 1. build the TF-IDF matrix
    # 2. use numpy.argsort on each row
    # 3. if TF-IDF scores tie, sort those n-grams alphabetically
    # 4. return the 3 n-grams with the largest TF-IDF scores for each document

    return distinctive_words


if __name__ == "__main__":
    from os import listdir
    from os.path import isfile, join

    print("*** Testing top_N_common ***")
    path = join("ngrams", "english.txt")
    print(top_N_common(path, 20, 4))
    print(top_N_common(path, 20, 4, threshold=50))

    print("\n*** Testing compare_langs ***")
    ngram_dir = "ngrams"
    file_list = [f for f in listdir(ngram_dir) if isfile(join(ngram_dir, f))]
    file_list.remove("mystery.txt")
    path_list = [join(ngram_dir, f) for f in file_list]
    test_file = join(ngram_dir, "mystery.txt")
    print(compare_langs(test_file, path_list, 20, 3))

    print("\n*** Testing build_doc_word_matrix ***")
    doclist = [join("lecs", "1_vidText.txt"), join("lecs", "2_vidText.txt")]
    docword, ngramlist = build_doc_word_matrix(doclist, 4)
    print(docword.shape)
    print(len(ngramlist))
    print(docword[0][0:10])
    print(ngramlist[0:10])
    print(docword[1][0:10])

    print("\n*** Testing build_tfidf_matrix ***")
    tfidf = build_tfidf_matrix(docword)
    print(tfidf.shape)
    print(tfidf[0][0:10])
    print(tfidf[1][0:10])

    print("\n*** Testing find_distinctive_ngrams ***")
    print(find_distinctive_ngrams(docword, ngramlist, doclist))
