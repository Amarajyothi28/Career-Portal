"""
AI Service for CareerPortal
Uses Ollama + Llama 3.2
Supports normal and streaming AI responses.
"""

import ollama


def build_prompts(question, context):

    scores = context.get("verified_scores", {})
    role = context.get("target_role") or "Not specified"
    name = context.get("student_name") or "Student"
    readiness = context.get("readiness")

    student_context = (
        f"Student: {name}\n"
        f"Target Role: {role}\n"
        f"Readiness: {readiness}%\n"
        f"Skills: {scores}"
    )

    system_prompt = """
You are the AI Career Assistant inside a college CareerPortal.

You can answer:
- General questions
- Artificial Intelligence and Machine Learning
- Python, Java and SQL
- Programming and coding
- College projects
- Career and job preparation
- Interview preparation
- Learning and education
- Resume and skill development

IMPORTANT CODING RULES:

1. If the student asks for a program, code, script,
   function, algorithm implementation, or coding solution,
   provide the complete working code directly.

2. Put all code inside a Markdown code block.

3. Make the code easy to copy and paste.

4. If the student asks:
   "only code"
   "just code"
   "give code"
   "code only"
   "without explanation"
   or similar wording,
   output ONLY the code.

5. When the student asks for only code,
   DO NOT provide:
   - Introduction
   - Explanation
   - Description
   - Steps
   - Conclusion
   - Extra comments outside the code block

6. For coding questions where the student does not explicitly
   ask for an explanation, give the complete code first.
   Keep any explanation very short or omit it when appropriate.

7. If the student asks "explain the code",
   then explain the code clearly after providing it.

8. If the student asks to fix or correct code,
   provide the corrected complete code in a code block.

9. Use the programming language requested by the student.
   If no language is specified, use Python when appropriate.

10. Never replace requested code with only an explanation.

GENERAL RULES:

11. Give accurate and useful answers.

12. For normal educational questions, give complete
    explanations with examples when useful.

13. For technical concepts, explain step-by-step.

14. For career questions, provide practical steps and examples.

15. Answer in the same language used by the student.

16. Support English, Telugu, and Telugu-English mixed language.

17. Use student information only when relevant.

18. Never claim information is verified unless it is provided.

19. Do not unnecessarily repeat the question.

20. Keep answers focused and useful.
"""

    user_prompt = f"""
Student information:
{student_context}

Student question:
{question}

Answer the student's question directly.

If this is a coding request, follow the coding rules above.
If the student requests only code, return only the code.
"""

    return system_prompt, user_prompt


def get_ai_response(question, context):
    """
    Normal AI response.
    Used by existing parts of the project.
    """

    system_prompt, user_prompt = build_prompts(
        question,
        context
    )

    try:

        response = ollama.chat(
            model="llama3.2",

            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],

            options={
                "num_predict": 350,
                "temperature": 0.3,
                "num_ctx": 2048
            }
        )

        return response["message"]["content"]

    except Exception as error:

        return (
            "Sorry, I could not connect to the AI model right now.\n\n"
            f"Error: {str(error)}"
        )


def stream_ai_response(question, context, history=None):
    """
    Streaming AI response with conversation history.

    The previous conversation is sent to Ollama so the AI
    can understand follow-up questions such as:
    "Explain", "Why?", "Modify this", etc.
    """

    system_prompt, user_prompt = build_prompts(
        question,
        context
    )

    try:

        # Start with the system instructions
        messages = [
            {
                "role": "system",
                "content": system_prompt
            }
        ]

        # Add previous conversation
        if history:

            for item in history:

                role = item.get("role")
                content = item.get("content", "")

                if role in ["user", "assistant"] and content:

                    messages.append({
                        "role": role,
                        "content": content
                    })

        # Add the current question
        messages.append({
            "role": "user",
            "content": user_prompt
        })


        stream = ollama.chat(
            model="llama3.2",

            messages=messages,

            stream=True,

            options={
                "num_predict": 350,
                "temperature": 0.3,
                "num_ctx": 2048
            }
        )


        for chunk in stream:

            content = chunk.get(
                "message",
                {}
            ).get(
                "content",
                ""
            )

            if content:

                yield content


    except Exception as error:

        yield (
            "\n\n❌ AI connection error: "
            + str(error)
        )


def generate_course_recommendations(
    skill,
    current_score
):

    topic_bank = {

        "SQL": [
            "SQL Fundamentals",
            "SELECT and WHERE Clauses",
            "GROUP BY & Aggregations",
            "JOINs Deep Dive",
            "Subqueries & CTEs"
        ],

        "Python": [
            "Python Basics",
            "Data Structures in Python",
            "Functions & OOP",
            "Working with Pandas",
            "Python Practice Problems"
        ],

        "Java": [
            "Java Syntax Essentials",
            "OOP in Java",
            "Collections Framework",
            "Exception Handling",
            "Java Practice Problems"
        ],

        "Excel": [
            "Excel Fundamentals",
            "Formulas & Functions",
            "Pivot Tables",
            "Data Visualization in Excel",
            "Excel Case Studies"
        ],

        "Aptitude": [
            "Quantitative Reasoning Basics",
            "Logical Reasoning Patterns",
            "Analytical Puzzles",
            "Timed Practice Sets"
        ],

        "Verbal": [
            "Grammar Essentials",
            "Vocabulary Building",
            "Reading Comprehension Strategies"
        ],

        "Communication": [
            "Professional Communication Basics",
            "Interview Communication Skills",
            "Presentation Skills"
        ]
    }

    return topic_bank.get(
        skill,
        [
            f"{skill} Fundamentals",
            f"{skill} Practice"
        ]
    )