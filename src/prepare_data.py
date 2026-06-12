import json
import pandas as pd
from bs4 import BeautifulSoup


# Configuration

MIN_QUESTION_SCORE = 2
MIN_ANSWER_LENGTH = 50

# Development mode
LIMIT_RECORDS = 50000

OUTPUT_FILE = "data/clean_documents.jsonl"


# Helpers

def clean_html(text):
    if pd.isna(text):
        return ""

    return BeautifulSoup(
        str(text),
        "html.parser"
    ).get_text(
        separator=" ",
        strip=True
    )


# Load Data

print("Loading datasets...")

questions = pd.read_csv(
    "data/Questions.csv",
    encoding="latin1"
)

answers = pd.read_csv(
    "data/Answers.csv",
    encoding="latin1"
)

tags = pd.read_csv(
    "data/Tags.csv",
    encoding="latin1"
)

print(f"Questions: {len(questions):,}")
print(f"Answers: {len(answers):,}")
print(f"Tags: {len(tags):,}")


# Filter Questions

questions = questions[
    questions["Score"] >= MIN_QUESTION_SCORE
]

print(
    f"Questions after score filter: {len(questions):,}"
)


# Best Answer Selection

print("Selecting best answers...")

answers = answers.sort_values(
    by="Score",
    ascending=False
)

best_answers = (
    answers.groupby("ParentId")
    .first()
    .reset_index()
)

print(
    f"Best answers selected: {len(best_answers):,}"
)


# Build Tag Map

print("Building tag mapping...")

tag_map = (
    tags.groupby("Id")["Tag"]
    .apply(list)
    .to_dict()
)

print("Tag mapping created.")


# Merge

print("Merging datasets...")

merged = questions.merge(
    best_answers,
    left_on="Id",
    right_on="ParentId",
    how="inner",
    suffixes=(
        "_question",
        "_answer"
    )
)

print(f"Merged rows: {len(merged):,}")


# Development Limit

if LIMIT_RECORDS:
    merged = merged.head(
        LIMIT_RECORDS
    )

    print(
        f"Development mode: "
        f"{len(merged):,} rows selected"
    )


# -----------------------------
# Create Documents
# -----------------------------

print("Creating documents...")

document_count = 0

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as outfile:

    for idx, row in merged.iterrows():

        if idx % 5000 == 0:
            print(
                f"Processed "
                f"{idx:,} rows..."
            )

        question_id = int(
            row["Id_question"]
        )

        title = clean_html(
            row.get("Title", "")
        )

        question_body = clean_html(
            row.get(
                "Body_question",
                ""
            )
        )

        answer_body = clean_html(
            row.get(
                "Body_answer",
                ""
            )
        )

        # Skip empty answers
        if not answer_body.strip():
            continue

        # Skip tiny answers
        if len(answer_body) < MIN_ANSWER_LENGTH:
            continue

        answer_score = row.get(
            "Score_answer",
            0
        )

        document = {
            "question_id": question_id,
            "title": title,
            "question": question_body,
            "answer": answer_body,
            "answer_score": (
                int(answer_score)
                if pd.notna(answer_score)
                else 0
            ),
            "tags": tag_map.get(
                question_id,
                []
            )
        }

        outfile.write(
            json.dumps(
                document,
                ensure_ascii=False
            )
            + "\n"
        )

        document_count += 1


print(
    f"\nDocuments created: "
    f"{document_count:,}"
)

print(
    f"Saved to: {OUTPUT_FILE}"
)