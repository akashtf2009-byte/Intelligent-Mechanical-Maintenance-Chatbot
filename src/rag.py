import re
import math
from collections import Counter

from langchain_text_splitters import RecursiveCharacterTextSplitter


def build_index(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=850,
        chunk_overlap=120
    )

    chunks = splitter.split_text(text)

    if not chunks:
        raise ValueError("No readable text found.")

    index = []

    for chunk in chunks:
        words = re.findall(r"\\b[a-zA-Z0-9]+\\b", chunk.lower())
        index.append(Counter(words))

    return index, chunks


def answer_question(question, index, chunks, top_k=4):
    query_words = re.findall(
        r"\\b[a-zA-Z0-9]+\\b",
        question.lower()
    )

    query_counts = Counter(query_words)

    scores = []

    for document in index:
        score = sum(
            count * (1 + math.log(1 + document[word]))
            for word, count in query_counts.items()
        )
        scores.append(score)

    best_ids = sorted(
        range(len(scores)),
        key=lambda i: scores[i],
        reverse=True
    )[:top_k]

    sources = [
        chunks[i]
        for i in best_ids
        if scores[i] > 0
    ]

    if not sources:
        return (
            "I could not find relevant information in the uploaded manual.",
            []
        )

    answer = (
        "I found relevant sections in your uploaded manual. "
        "Please review the following references."
    )

    return answer, sources
