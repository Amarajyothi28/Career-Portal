"""
questions.py
------------
Static MCQ question banks used by the Skill Testing module.
Each question: {"q": "...", "options": [...], "answer": index}
Kept simple and hardcoded for prototype purposes.
"""

QUESTION_BANKS = {
    "Python": [
        {"q": "What is the output of print(type(5/2)) in Python 3?", "options": ["<class 'int'>", "<class 'float'>", "<class 'str'>", "Error"], "answer": 1},
        {"q": "Which keyword is used to define a function in Python?", "options": ["func", "def", "function", "lambda"], "answer": 1},
        {"q": "What does len([1,2,3]) return?", "options": ["2", "3", "4", "Error"], "answer": 1},
        {"q": "Which data type is immutable in Python?", "options": ["List", "Dictionary", "Tuple", "Set"], "answer": 2},
        {"q": "What does the 'self' keyword refer to in a class method?", "options": ["The class itself", "The current instance", "A global variable", "Nothing, it's optional"], "answer": 1},
        {"q": "Which of these creates a list comprehension?", "options": ["[x for x in range(5)]", "(x for x in range(5))", "{x for x in range(5)}", "list(x in range(5))"], "answer": 0},
        {"q": "What is the correct way to open a file for reading in Python?", "options": ["open('f.txt','w')", "open('f.txt','r')", "read('f.txt')", "file('f.txt')"], "answer": 1},
        {"q": "What does 'pip' stand for in Python packaging?", "options": ["Python Install Package", "Pip Installs Packages", "Package Install Python", "Python Internal Package"], "answer": 1},
    ],
    "SQL": [
        {"q": "Which SQL clause is used to filter rows?", "options": ["SELECT", "WHERE", "ORDER BY", "GROUP BY"], "answer": 1},
        {"q": "Which keyword combines rows from two or more tables?", "options": ["MERGE", "JOIN", "UNION ALL", "COMBINE"], "answer": 1},
        {"q": "What does GROUP BY do?", "options": ["Sorts results", "Groups rows sharing a value for aggregation", "Filters duplicate rows", "Joins two tables"], "answer": 1},
        {"q": "Which command removes a table completely from the database?", "options": ["DELETE TABLE", "REMOVE TABLE", "DROP TABLE", "CLEAR TABLE"], "answer": 2},
        {"q": "What does the COUNT(*) function return?", "options": ["Sum of a column", "Number of rows", "Average value", "Max value"], "answer": 1},
        {"q": "Which clause filters groups after a GROUP BY?", "options": ["WHERE", "HAVING", "FILTER", "LIMIT"], "answer": 1},
        {"q": "A primary key must be:", "options": ["Unique and not null", "Always text", "Nullable", "Duplicated"], "answer": 0},
        {"q": "Which JOIN returns all rows from the left table and matched rows from the right?", "options": ["INNER JOIN", "RIGHT JOIN", "LEFT JOIN", "CROSS JOIN"], "answer": 2},
    ],
    "Java": [
        {"q": "Which keyword is used to inherit a class in Java?", "options": ["implements", "extends", "inherits", "super"], "answer": 1},
        {"q": "What is the entry point method of a Java application?", "options": ["start()", "main()", "run()", "init()"], "answer": 1},
        {"q": "Which of these is NOT a Java primitive type?", "options": ["int", "boolean", "String", "double"], "answer": 2},
        {"q": "What does JVM stand for?", "options": ["Java Virtual Machine", "Java Verified Method", "Joint Virtual Machine", "Java Variable Method"], "answer": 0},
        {"q": "Which collection does not allow duplicate elements?", "options": ["List", "Set", "ArrayList", "LinkedList"], "answer": 1},
        {"q": "Which keyword is used to handle exceptions?", "options": ["catch", "except", "handle", "error"], "answer": 0},
        {"q": "What is method overriding?", "options": ["Same method name with different parameters in same class", "Redefining a parent class method in a child class", "Deleting a method", "Calling a method twice"], "answer": 1},
        {"q": "Which access modifier makes a member visible only within its own class?", "options": ["public", "protected", "private", "default"], "answer": 2},
    ],
    "Excel": [
        {"q": "Which function adds a range of numbers in Excel?", "options": ["=TOTAL()", "=SUM()", "=ADD()", "=PLUS()"], "answer": 1},
        {"q": "Which feature summarizes large datasets into a compact table?", "options": ["VLOOKUP", "Pivot Table", "Conditional Formatting", "Data Validation"], "answer": 1},
        {"q": "What does VLOOKUP search by default?", "options": ["Rows", "The first column of a range", "The last column", "Column headers only"], "answer": 1},
        {"q": "Which symbol makes a cell reference absolute?", "options": ["#", "$", "&", "@"], "answer": 1},
        {"q": "Which chart type is best to show proportion of a whole?", "options": ["Line chart", "Pie chart", "Scatter plot", "Histogram"], "answer": 1},
        {"q": "What does the IF() function do?", "options": ["Sorts data", "Performs a logical test and returns a value", "Counts cells", "Formats text"], "answer": 1},
        {"q": "Which shortcut is used to create a chart quickly in Excel?", "options": ["F11", "F5", "Ctrl+C", "Ctrl+P"], "answer": 0},
        {"q": "What does COUNTIF() do?", "options": ["Counts all cells", "Counts cells meeting a condition", "Sums cells meeting a condition", "Averages cells"], "answer": 1},
    ],
    "Aptitude": [
        {"q": "If a train travels 60km in 1.5 hours, what is its speed?", "options": ["30 km/h", "40 km/h", "45 km/h", "50 km/h"], "answer": 1},
        {"q": "Find the next number: 2, 4, 8, 16, ?", "options": ["18", "24", "32", "20"], "answer": 2},
        {"q": "A shopkeeper sells an item at 20% profit. If cost price is 500, selling price is?", "options": ["520", "550", "600", "580"], "answer": 2},
        {"q": "If 5 workers finish a job in 10 days, how many days for 10 workers?", "options": ["5", "10", "20", "2"], "answer": 0},
        {"q": "What is 15% of 200?", "options": ["20", "25", "30", "35"], "answer": 2},
        {"q": "Find the odd one out: Circle, Square, Triangle, Sphere", "options": ["Circle", "Square", "Triangle", "Sphere"], "answer": 3},
        {"q": "A is taller than B, B is taller than C. Who is shortest?", "options": ["A", "B", "C", "Cannot determine"], "answer": 2},
        {"q": "Simplify: (12 + 8) / 4", "options": ["3", "4", "5", "6"], "answer": 2},
    ],
    "Verbal": [
        {"q": "Choose the correctly spelled word.", "options": ["Recieve", "Receive", "Receve", "Receeve"], "answer": 1},
        {"q": "Synonym of 'Abundant':", "options": ["Scarce", "Plentiful", "Empty", "Limited"], "answer": 1},
        {"q": "Antonym of 'Optimistic':", "options": ["Hopeful", "Positive", "Pessimistic", "Cheerful"], "answer": 2},
        {"q": "Choose the grammatically correct sentence.", "options": ["He don't like it.", "He doesn't likes it.", "He doesn't like it.", "He not like it."], "answer": 2},
        {"q": "Fill in the blank: She ___ to the market yesterday.", "options": ["go", "goes", "went", "going"], "answer": 2},
        {"q": "What is the plural of 'Analysis'?", "options": ["Analysises", "Analyses", "Analysis's", "Analysi"], "answer": 1},
        {"q": "Identify the noun in: 'The quick brown fox jumps.'", "options": ["Quick", "Brown", "Fox", "Jumps"], "answer": 2},
        {"q": "Choose the correct passive voice: 'She wrote a letter.'", "options": ["A letter was written by her.", "A letter is written by her.", "A letter writes her.", "She was written a letter."], "answer": 0},
    ],
    "Communication": [
        {"q": "[Simulated] In a professional email, which greeting is most appropriate?", "options": ["Hey!", "Dear Sir/Madam,", "Yo,", "Sup,"], "answer": 1},
        {"q": "[Simulated] During an interview, active listening is best shown by:", "options": ["Interrupting frequently", "Nodding and asking relevant follow-up questions", "Looking at your phone", "Staying silent throughout"], "answer": 1},
        {"q": "[Simulated] Which is an example of clear, concise communication?", "options": ["A long rambling explanation", "A direct, structured point with examples", "Using jargon the listener won't understand", "Avoiding eye contact"], "answer": 1},
        {"q": "[Simulated] When giving feedback to a teammate, it's best to:", "options": ["Be vague to avoid conflict", "Be specific, constructive, and respectful", "Criticize in front of everyone", "Avoid giving feedback"], "answer": 1},
        {"q": "[Simulated] The best way to handle a disagreement in a team meeting is to:", "options": ["Raise your voice", "Listen, then calmly present your viewpoint with reasons", "Leave the meeting", "Ignore it"], "answer": 1},
        {"q": "[Simulated] Which body language signals confidence in a presentation?", "options": ["Slouching", "Avoiding eye contact", "Upright posture and steady eye contact", "Crossed arms and looking down"], "answer": 2},
    ],
}


def get_questions(skill, limit=5):
    bank = QUESTION_BANKS.get(skill, [])
    return bank[:limit]