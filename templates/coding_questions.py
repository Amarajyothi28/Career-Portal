# ============================================================
# CAREERPORTAL CODING QUESTION BANK
# ============================================================

CODING_QUESTIONS = [

    {
        "id": 1,
        "title": "Find the Largest Number",
        "difficulty": "Easy",
        "description": "Find the largest number in a list.",
        "function_name": "find_largest",
        "skills": ["Python", "Arrays", "Problem Solving"],
        "starter_code": """def find_largest(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [10, 5, 28, 16], "expected": 28},
            {"input": [3, 7, 2, 9], "expected": 9},
            {"input": [-5, -2, -10], "expected": -2}
        ]
    },

    {
        "id": 2,
        "title": "Check Palindrome",
        "difficulty": "Easy",
        "description": "Check whether a string is a palindrome.",
        "function_name": "is_palindrome",
        "skills": ["Python", "Strings"],
        "starter_code": """def is_palindrome(s):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": "madam", "expected": True},
            {"input": "hello", "expected": False},
            {"input": "level", "expected": True}
        ]
    },

    {
        "id": 3,
        "title": "Count Vowels",
        "difficulty": "Easy",
        "description": "Count the number of vowels in a string.",
        "function_name": "count_vowels",
        "skills": ["Python", "Strings"],
        "starter_code": """def count_vowels(s):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": "hello", "expected": 2},
            {"input": "python", "expected": 1},
            {"input": "education", "expected": 5}
        ]
    },

    {
        "id": 4,
        "title": "Reverse a String",
        "difficulty": "Easy",
        "description": "Return the reverse of a string.",
        "function_name": "reverse_string",
        "skills": ["Python", "Strings"],
        "starter_code": """def reverse_string(s):
    return s[::-1]
""",
        "test_cases": [
            {"input": "hello", "expected": "olleh"},
            {"input": "python", "expected": "nohtyp"}
        ]
    },

    {
        "id": 5,
        "title": "Sum of Array",
        "difficulty": "Easy",
        "description": "Find the sum of all numbers in an array.",
        "function_name": "array_sum",
        "skills": ["Python", "Arrays"],
        "starter_code": """def array_sum(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [1, 2, 3, 4], "expected": 10},
            {"input": [10, 20, 30], "expected": 60}
        ]
    },

    {
        "id": 6,
        "title": "Find Minimum",
        "difficulty": "Easy",
        "description": "Find the smallest number in an array.",
        "function_name": "find_minimum",
        "skills": ["Python", "Arrays"],
        "starter_code": """def find_minimum(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [5, 2, 8, 1], "expected": 1},
            {"input": [10, 20, 3], "expected": 3}
        ]
    },

    {
        "id": 7,
        "title": "Count Even Numbers",
        "difficulty": "Easy",
        "description": "Count the even numbers in an array.",
        "function_name": "count_even",
        "skills": ["Python", "Arrays", "Loops"],
        "starter_code": """def count_even(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [1, 2, 3, 4, 6], "expected": 3},
            {"input": [1, 3, 5], "expected": 0}
        ]
    },

    {
        "id": 8,
        "title": "Count Odd Numbers",
        "difficulty": "Easy",
        "description": "Count the odd numbers in an array.",
        "function_name": "count_odd",
        "skills": ["Python", "Arrays", "Loops"],
        "starter_code": """def count_odd(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [1, 2, 3, 4, 5], "expected": 3},
            {"input": [2, 4, 6], "expected": 0}
        ]
    },

    {
        "id": 9,
        "title": "Factorial",
        "difficulty": "Easy",
        "description": "Find the factorial of a number.",
        "function_name": "factorial",
        "skills": ["Python", "Numbers"],
        "starter_code": """def factorial(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 5, "expected": 120},
            {"input": 4, "expected": 24},
            {"input": 0, "expected": 1}
        ]
    },

    {
        "id": 10,
        "title": "Fibonacci Number",
        "difficulty": "Easy",
        "description": "Find the nth Fibonacci number.",
        "function_name": "fibonacci",
        "skills": ["Python", "Algorithms"],
        "starter_code": """def fibonacci(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 0, "expected": 0},
            {"input": 1, "expected": 1},
            {"input": 7, "expected": 13}
        ]
    },

    {
        "id": 11,
        "title": "Check Prime",
        "difficulty": "Easy",
        "description": "Check whether a number is prime.",
        "function_name": "is_prime",
        "skills": ["Python", "Numbers"],
        "starter_code": """def is_prime(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 7, "expected": True},
            {"input": 10, "expected": False}
        ]
    },

    {
        "id": 12,
        "title": "Sum of Digits",
        "difficulty": "Easy",
        "description": "Find the sum of digits of a number.",
        "function_name": "sum_digits",
        "skills": ["Python", "Numbers"],
        "starter_code": """def sum_digits(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 1234, "expected": 10},
            {"input": 999, "expected": 27}
        ]
    },

    {
        "id": 13,
        "title": "Reverse Number",
        "difficulty": "Easy",
        "description": "Reverse the digits of a number.",
        "function_name": "reverse_number",
        "skills": ["Python", "Numbers"],
        "starter_code": """def reverse_number(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 1234, "expected": 4321},
            {"input": 987, "expected": 789}
        ]
    },

    {
        "id": 14,
        "title": "Count Digits",
        "difficulty": "Easy",
        "description": "Count the number of digits.",
        "function_name": "count_digits",
        "skills": ["Python", "Numbers"],
        "starter_code": """def count_digits(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 12345, "expected": 5},
            {"input": 99, "expected": 2}
        ]
    },

    {
        "id": 15,
        "title": "Second Largest",
        "difficulty": "Easy",
        "description": "Find the second largest distinct number.",
        "function_name": "second_largest",
        "skills": ["Python", "Arrays"],
        "starter_code": """def second_largest(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [10, 5, 8, 20], "expected": 10},
            {"input": [3, 7, 9], "expected": 7}
        ]
    },

    {
        "id": 16,
        "title": "Remove Duplicates",
        "difficulty": "Easy",
        "description": "Remove duplicate elements while preserving order.",
        "function_name": "remove_duplicates",
        "skills": ["Python", "Arrays"],
        "starter_code": """def remove_duplicates(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [1, 2, 2, 3], "expected": [1, 2, 3]},
            {"input": [5, 5, 5], "expected": [5]}
        ]
    },

    {
        "id": 17,
        "title": "Linear Search",
        "difficulty": "Easy",
        "description": "Find the index of a target element.",
        "function_name": "linear_search",
        "skills": ["Python", "Searching"],
        "starter_code": """def linear_search(arr, target):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ([10, 20, 30], 20), "expected": 1},
            {"input": ([1, 2, 3], 5), "expected": -1}
        ]
    },

    {
        "id": 18,
        "title": "Count Occurrences",
        "difficulty": "Easy",
        "description": "Count occurrences of a target.",
        "function_name": "count_occurrences",
        "skills": ["Python", "Arrays"],
        "starter_code": """def count_occurrences(arr, target):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ([1, 2, 2, 3], 2), "expected": 2},
            {"input": ([5, 5, 5], 5), "expected": 3}
        ]
    },

    {
        "id": 19,
        "title": "Merge Two Arrays",
        "difficulty": "Easy",
        "description": "Merge two arrays.",
        "function_name": "merge_arrays",
        "skills": ["Python", "Arrays"],
        "starter_code": """def merge_arrays(a, b):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ([1, 2], [3, 4]), "expected": [1, 2, 3, 4]},
            {"input": ([], [1, 2]), "expected": [1, 2]}
        ]
    },

    {
        "id": 20,
        "title": "Check Anagram",
        "difficulty": "Easy",
        "description": "Check whether two strings are anagrams.",
        "function_name": "is_anagram",
        "skills": ["Python", "Strings"],
        "starter_code": """def is_anagram(a, b):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ("listen", "silent"), "expected": True},
            {"input": ("hello", "world"), "expected": False}
        ]
    },

    {
        "id": 21,
        "title": "Character Frequency",
        "difficulty": "Medium",
        "description": "Count the frequency of a character.",
        "function_name": "char_frequency",
        "skills": ["Python", "Hashing"],
        "starter_code": """def char_frequency(s, ch):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ("banana", "a"), "expected": 3},
            {"input": ("hello", "l"), "expected": 2}
        ]
    },

    {
        "id": 22,
        "title": "First Non-Repeating Character",
        "difficulty": "Medium",
        "description": "Find the first character that does not repeat.",
        "function_name": "first_unique",
        "skills": ["Python", "Hashing", "Strings"],
        "starter_code": """def first_unique(s):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": "swiss", "expected": "w"},
            {"input": "aabb", "expected": ""}
        ]
    },

    {
        "id": 23,
        "title": "Two Sum",
        "difficulty": "Medium",
        "description": "Find two indices whose values add to target.",
        "function_name": "two_sum",
        "skills": ["Python", "Arrays", "Hashing"],
        "starter_code": """def two_sum(arr, target):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ([2, 7, 11, 15], 9), "expected": [0, 1]},
            {"input": ([3, 2, 4], 6), "expected": [1, 2]}
        ]
    },

    {
        "id": 24,
        "title": "Move Zeros",
        "difficulty": "Medium",
        "description": "Move all zeros to the end.",
        "function_name": "move_zeros",
        "skills": ["Python", "Arrays"],
        "starter_code": """def move_zeros(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [0, 1, 0, 3, 12], "expected": [1, 3, 12, 0, 0]},
            {"input": [0, 0, 1], "expected": [1, 0, 0]}
        ]
    },

    {
        "id": 25,
        "title": "Rotate Array",
        "difficulty": "Medium",
        "description": "Rotate an array to the right by k positions.",
        "function_name": "rotate_array",
        "skills": ["Python", "Arrays"],
        "starter_code": """def rotate_array(arr, k):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ([1, 2, 3, 4, 5], 2), "expected": [4, 5, 1, 2, 3]},
            {"input": ([1, 2, 3], 1), "expected": [3, 1, 2]}
        ]
    },

    {
        "id": 26,
        "title": "Binary Search",
        "difficulty": "Medium",
        "description": "Search for a target in a sorted array.",
        "function_name": "binary_search",
        "skills": ["Python", "Searching", "Algorithms"],
        "starter_code": """def binary_search(arr, target):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ([1, 3, 5, 7, 9], 7), "expected": 3},
            {"input": ([1, 2, 4, 8], 6), "expected": -1}
        ]
    },

    {
        "id": 27,
        "title": "Bubble Sort",
        "difficulty": "Medium",
        "description": "Sort an array using bubble sort.",
        "function_name": "bubble_sort",
        "skills": ["Python", "Sorting"],
        "starter_code": """def bubble_sort(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [5, 2, 8, 1], "expected": [1, 2, 5, 8]},
            {"input": [3, 2, 1], "expected": [1, 2, 3]}
        ]
    },

    {
        "id": 28,
        "title": "Selection Sort",
        "difficulty": "Medium",
        "description": "Sort an array using selection sort.",
        "function_name": "selection_sort",
        "skills": ["Python", "Sorting"],
        "starter_code": """def selection_sort(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [64, 25, 12, 22], "expected": [12, 22, 25, 64]},
            {"input": [3, 1, 2], "expected": [1, 2, 3]}
        ]
    },

    {
        "id": 29,
        "title": "Insertion Sort",
        "difficulty": "Medium",
        "description": "Sort an array using insertion sort.",
        "function_name": "insertion_sort",
        "skills": ["Python", "Sorting"],
        "starter_code": """def insertion_sort(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [5, 3, 4, 1], "expected": [1, 3, 4, 5]},
            {"input": [4, 2, 1], "expected": [1, 2, 4]}
        ]
    },

    {
        "id": 30,
        "title": "Intersection of Arrays",
        "difficulty": "Medium",
        "description": "Find common unique elements.",
        "function_name": "intersection",
        "skills": ["Python", "Arrays", "Hashing"],
        "starter_code": """def intersection(a, b):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ([1, 2, 2, 3], [2, 3, 4]), "expected": [2, 3]},
            {"input": ([1, 2], [3, 4]), "expected": []}
        ]
    },

    {
        "id": 31,
        "title": "Missing Number",
        "difficulty": "Medium",
        "description": "Find the missing number from 0 to n.",
        "function_name": "missing_number",
        "skills": ["Python", "Arrays", "Math"],
        "starter_code": """def missing_number(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [3, 0, 1], "expected": 2},
            {"input": [0, 1], "expected": 2}
        ]
    },

    {
        "id": 32,
        "title": "Majority Element",
        "difficulty": "Medium",
        "description": "Find the majority element.",
        "function_name": "majority_element",
        "skills": ["Python", "Arrays"],
        "starter_code": """def majority_element(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [3, 2, 3], "expected": 3},
            {"input": [2, 2, 1, 1, 1, 2, 2], "expected": 2}
        ]
    },

    {
        "id": 33,
        "title": "Maximum Subarray Sum",
        "difficulty": "Medium",
        "description": "Find the maximum contiguous subarray sum.",
        "function_name": "max_subarray",
        "skills": ["Python", "Dynamic Programming"],
        "starter_code": """def max_subarray(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [-2,1,-3,4,-1,2,1,-5,4], "expected": 6},
            {"input": [1], "expected": 1}
        ]
    },

    {
        "id": 34,
        "title": "Climbing Stairs",
        "difficulty": "Medium",
        "description": "Find the number of ways to climb n stairs.",
        "function_name": "climb_stairs",
        "skills": ["Python", "Dynamic Programming"],
        "starter_code": """def climb_stairs(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 2, "expected": 2},
            {"input": 3, "expected": 3},
            {"input": 5, "expected": 8}
        ]
    },

    {
        "id": 35,
        "title": "Power of Two",
        "difficulty": "Easy",
        "description": "Check whether a number is a power of two.",
        "function_name": "is_power_two",
        "skills": ["Python", "Bit Manipulation"],
        "starter_code": """def is_power_two(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 16, "expected": True},
            {"input": 18, "expected": False}
        ]
    },

    {
        "id": 36,
        "title": "Count Set Bits",
        "difficulty": "Medium",
        "description": "Count the number of 1 bits.",
        "function_name": "count_bits",
        "skills": ["Python", "Bit Manipulation"],
        "starter_code": """def count_bits(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 7, "expected": 3},
            {"input": 8, "expected": 1}
        ]
    },

    {
        "id": 37,
        "title": "GCD of Two Numbers",
        "difficulty": "Medium",
        "description": "Find the greatest common divisor.",
        "function_name": "gcd",
        "skills": ["Python", "Math"],
        "starter_code": """def gcd(a, b):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": (12, 18), "expected": 6},
            {"input": (20, 8), "expected": 4}
        ]
    },

    {
        "id": 38,
        "title": "LCM of Two Numbers",
        "difficulty": "Medium",
        "description": "Find the least common multiple.",
        "function_name": "lcm",
        "skills": ["Python", "Math"],
        "starter_code": """def lcm(a, b):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": (4, 6), "expected": 12},
            {"input": (5, 10), "expected": 10}
        ]
    },

    {
        "id": 39,
        "title": "Armstrong Number",
        "difficulty": "Medium",
        "description": "Check whether a number is an Armstrong number.",
        "function_name": "is_armstrong",
        "skills": ["Python", "Numbers"],
        "starter_code": """def is_armstrong(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 153, "expected": True},
            {"input": 123, "expected": False}
        ]
    },

    {
        "id": 40,
        "title": "Perfect Number",
        "difficulty": "Medium",
        "description": "Check whether a number is perfect.",
        "function_name": "is_perfect",
        "skills": ["Python", "Math"],
        "starter_code": """def is_perfect(n):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": 6, "expected": True},
            {"input": 10, "expected": False}
        ]
    },

    {
        "id": 41,
        "title": "Valid Parentheses",
        "difficulty": "Hard",
        "description": "Check whether brackets are balanced.",
        "function_name": "valid_parentheses",
        "skills": ["Python", "Stack"],
        "starter_code": """def valid_parentheses(s):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": "()", "expected": True},
            {"input": "(]", "expected": False}
        ]
    },

    {
        "id": 42,
        "title": "Longest Common Prefix",
        "difficulty": "Medium",
        "description": "Find the longest common prefix.",
        "function_name": "longest_prefix",
        "skills": ["Python", "Strings"],
        "starter_code": """def longest_prefix(words):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ["flower", "flow", "flight"], "expected": "fl"},
            {"input": ["dog", "racecar", "car"], "expected": ""}
        ]
    },

    {
        "id": 43,
        "title": "Longest Word",
        "difficulty": "Easy",
        "description": "Find the longest word.",
        "function_name": "longest_word",
        "skills": ["Python", "Strings"],
        "starter_code": """def longest_word(words):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": ["cat", "elephant", "dog"], "expected": "elephant"},
            {"input": ["python", "java"], "expected": "python"}
        ]
    },

    {
        "id": 44,
        "title": "Word Count",
        "difficulty": "Easy",
        "description": "Count words in a sentence.",
        "function_name": "word_count",
        "skills": ["Python", "Strings"],
        "starter_code": """def word_count(s):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": "hello world", "expected": 2},
            {"input": "Python is easy", "expected": 3}
        ]
    },

    {
        "id": 45,
        "title": "Remove Spaces",
        "difficulty": "Easy",
        "description": "Remove all spaces from a string.",
        "function_name": "remove_spaces",
        "skills": ["Python", "Strings"],
        "starter_code": """def remove_spaces(s):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": "hello world", "expected": "helloworld"},
            {"input": "a b c", "expected": "abc"}
        ]
    },

    {
        "id": 46,
        "title": "Sum of Even Numbers",
        "difficulty": "Easy",
        "description": "Find the sum of all even numbers.",
        "function_name": "sum_even",
        "skills": ["Python", "Arrays"],
        "starter_code": """def sum_even(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [1,2,3,4], "expected": 6},
            {"input": [2,4,6], "expected": 12}
        ]
    },

    {
        "id": 47,
        "title": "Product of Array",
        "difficulty": "Easy",
        "description": "Find the product of all array elements.",
        "function_name": "array_product",
        "skills": ["Python", "Arrays"],
        "starter_code": """def array_product(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [1,2,3,4], "expected": 24},
            {"input": [5,2], "expected": 10}
        ]
    },

    {
        "id": 48,
        "title": "Range Difference",
        "difficulty": "Easy",
        "description": "Find largest minus smallest.",
        "function_name": "range_difference",
        "skills": ["Python", "Arrays"],
        "starter_code": """def range_difference(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [1,5,9], "expected": 8},
            {"input": [10,20,30], "expected": 20}
        ]
    },

    {
        "id": 49,
        "title": "Check Sorted Array",
        "difficulty": "Easy",
        "description": "Check whether an array is sorted.",
        "function_name": "is_sorted",
        "skills": ["Python", "Arrays"],
        "starter_code": """def is_sorted(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [1,2,3,4], "expected": True},
            {"input": [1,3,2], "expected": False}
        ]
    },

    {
        "id": 50,
        "title": "Find Duplicate",
        "difficulty": "Medium",
        "description": "Find a duplicate number.",
        "function_name": "find_duplicate",
        "skills": ["Python", "Arrays", "Hashing"],
        "starter_code": """def find_duplicate(arr):
    # Write your code here
    pass
""",
        "test_cases": [
            {"input": [1,3,4,2,2], "expected": 2},
            {"input": [3,1,3,4,2], "expected": 3}
        ]
    }
]


def get_coding_question(question_id):
    for question in CODING_QUESTIONS:
        if question["id"] == question_id:
            return question
    return None


def get_questions_by_difficulty(difficulty):
    return [
        q for q in CODING_QUESTIONS
        if q["difficulty"].lower() == difficulty.lower()
    ]


def get_questions_by_skill(skill):
    return [
        q for q in CODING_QUESTIONS
        if skill.lower() in [
            s.lower() for s in q.get("skills", [])
        ]
    ]


def get_question_count():
    return len(CODING_QUESTIONS)