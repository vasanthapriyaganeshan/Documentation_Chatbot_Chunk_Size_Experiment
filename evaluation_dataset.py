import pandas as pd

data = [
    {
        "question": "What is the attendance requirement?",
        "expected_answer": "80%",
        "document": "Students must maintain 80% attendance."
    },
    {
        "question": "What is the exam fee?",
        "expected_answer": "2000",
        "document": "The examination fee is Rs. 2000."
    },
    {
        "question": "What are the library timings?",
        "expected_answer": "9 AM to 5 PM",
        "document": "Library timing is 9 AM to 5 PM."
    },
    {
        "question": "What is the admission deadline?",
        "expected_answer": "June 30",
        "document": "The admission deadline is June 30."
    }
]

df = pd.DataFrame(data)

df.to_csv("evaluation_dataset.csv", index=False)

print("Evaluation Dataset Created")
print(df)