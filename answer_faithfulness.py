context = """
Students must maintain 80% attendance
to become eligible for examinations.
"""

question = "What is the attendance requirement?"

answers = {
    300: "Students must maintain 80% attendance.",
    500: "Students must maintain 80% attendance.",
    800: "Students must maintain 90% attendance.",
    1000: "Students must maintain 80% attendance."
}

for size, answer in answers.items():

    print("\nChunk Size:", size)
    print("Question:", question)
    print("Answer:", answer)

    if "80%" in answer and "80%" in context:
        print("Faithfulness: Correct")

    else:
        print("Faithfulness: Incorrect")