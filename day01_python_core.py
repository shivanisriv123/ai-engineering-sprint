"""Day 1 — Python core I. Implement each function; do not change signatures.
Run: python -m pytest test_day01.py -q
Goal: all tests green, then explain each choice out loud (complexity included).
"""
import string

def count_words(text: str) -> dict:
    """Lowercase, split on whitespace, return {word: count}. Empty -> {}."""
    dict1 = {}
    for word in text.lower().split():
        dict1[word] = dict1.get(word,0)+1
    return (dict1)


def dedupe_preserve_order(items: list) -> list:
    """Remove duplicates, keep first occurrence order."""
    dict1 = {}
    for item in items:
        dict1[item] = dict1.get(item,0) + 1
    return(list(dict1))


def group_by_length(words: list) -> dict:
    """Return {length: [words of that length, in original order]}."""
    dict1 = {}
    for word in words:
        length = len(word)
        dict1[length] = dict1.get(length,[]) + [word]
    return dict1
print(group_by_length(["a", "bb", "c", "dd"]))


def top_k_frequent(items: list, k: int) -> list:
    """k most frequent items, most frequent first. Ties: first-seen first. k<=0 -> []."""
    dict1 = {}
    list1 = []
    if k == 0  :
        return ([])
    if items is None:
        return([])
    if k > len(items):
        return(items)
    for item in items:
        dict1[item] = dict1.get(item,0) +1 
    sorted_dict1 = dict(sorted(dict1.items(),key = lambda x:x[1], reverse=True))
    for item in list(sorted_dict1):
        list1.append(item)
        if len(list1) >= k:
            return(list1)
print(top_k_frequent(["a", "b", "a", "c", "b", "a"], 2))


def flatten(nested: list) -> list:
    """Flatten one level: [[1,2],[3]] -> [1,2,3]."""
    return [x for item in nested for x in item]
print(flatten([[1,2],[3]]))


def reverse_words(sentence: str) -> str:
    """'the sky is blue' -> 'blue is sky the'. Collapse extra spaces."""
    length = len(sentence)
    list1 = []
    for word in sentence.split():
        list1.append(word)
    reverseword = " ".join(list1[::-1])
    return reverseword
print(reverse_words('blue is sky the'))

def is_palindrome(text: str) -> bool:
    #list1 = ([w.lower().strip(string.punctuation) for w in text.split()])
    #text = "".join([w for w in list1])
    i = 0
    j = len(text) - 1
    while i < j:
        while not text[i].isalnum() and i+1 <= len(text)-1 :
            i += 1
        while not text[j].isalnum() and j-1 >= 0:
            j -= 1
        print(text[i], " ", text[j],i ,j)
        if text[i].lower() != text[j].lower():
           return False
        i += 1
        j -= 1
    return True
    

def char_frequency(text: str) -> dict:
    """Count every character exactly as-is (case-sensitive, spaces included)."""
    dict1 = {}
    for w in text:
        dict1[w]= dict1.get(w,0)+1
    return (dict1)


def merge_dicts_sum(a: dict, b: dict) -> dict:
    """New dict; values for shared keys are summed. Do not mutate inputs."""
    dict1 ={}
    list1 = set()
    for item in list(a):
        list1.add(item)
    for item in list(b):
          list1.add(item)
    for item in list1:
        dict1[item] = a.get(item,0)+b.get(item,0)
    return (dict1)

def chunk_list(items: list, size: int) -> list:
    """Split into chunks of `size` (last may be shorter). size<=0 -> ValueError."""
    if size <= 0:
        raise ValueError("size must be a positive integer")
    list1= []
    n=0
    length = len(items)
    while n < length:
     list1.append(items[n:n+size])
     n += size
    return list1

print(chunk_list([1, 2, 3, 4, 5], 2))



def first_duplicate(items: list):
    """First value that appears for the second time, else None."""
    seen = []
    for item in items:
        if item in seen:
            return item
        seen.append(item)
    return None
print(first_duplicate([2, 1, 3, 1, 2]))

def rotate_list(items: list, k: int) -> list:
    """Rotate right by k (k may exceed len). Empty -> []. Do not mutate input."""
    itemCopy = items.copy()
    length = len(itemCopy)
    return (itemCopy[length-k:]+itemCopy[:length-k])

def sort_by_value_desc(d: dict) -> list:
    """Return list of (key, value) sorted by value descending, ties by key ascending."""
    d= dict(sorted(d.items(),key= lambda x:x[0]))
    d= dict(sorted(d.items(),key= lambda x:x[1],reverse=True))
    return list([(key,value) for (key,value) in d.items()])
print(sort_by_value_desc({"b": 2, "a": 2, "c": 5}))

def squares_of_evens(numbers: list) -> list:
    """One comprehension: squares of even numbers, original order."""
    return ([x*x for x in numbers if x%2 == 0])
print(squares_of_evens([1, 2, 3, 4]))

def index_of_max(numbers: list) -> int:
    """Index of the maximum (first if tied). Empty -> ValueError."""
    if not numbers:
            raise ValueError("List cannot be empty")
    item = max(numbers)
    for idx,i in enumerate(numbers):
       if i == item:
           return(idx)

def common_elements(a: list, b: list) -> list:
    """Elements in both, deduplicated, in a's order."""
   # common_element = set()
    common_element = list(set(a) & set(b))
    return (common_element)
print(common_elements([1, 2, 2, 3], [2, 3, 4]))

def word_lengths(sentence: str) -> dict:
    """{word: len(word)} for unique words, first-seen order."""
    dict1 = {}
    for words in sentence.split():
           dict1[words] = len(words)
    return dict1
print(word_lengths("hi there hi"))
def running_total(numbers: list) -> list:
    """[1,2,3] -> [1,3,6]."""
    list1 = []
    total = 0
    for item in numbers:
        total += item
        list1.append(total)
    return list1
print(running_total([1, 2, 3]))

def safe_divide(a: float, b: float):
    """a/b, or None if b == 0. Use try/except, not an if."""
    try:
        return a / b
    except ZeroDivisionError:
        return None

def parse_ints(text: str) -> list:
    """'1, 2,x,3' -> [1,2,3]; skip anything that is not a valid int."""
    return [int(w) for w in text if w.isnumeric() == True]
