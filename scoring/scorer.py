
import math

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_command_scores(user_instruction, available_commands):
    """
    Calculate similarity scores between user instruction
    and available YAML command definitions.
    """

    # Validate user instruction
    if not isinstance(user_instruction, str):
        return []

    user_instruction = user_instruction.strip()

    if not user_instruction or not any(
        char.isalnum() for char in user_instruction
    ):
        return []

    # Validate available commands
    if not isinstance(available_commands, list):
        return []

    if not available_commands:
        return []

    # Validate command definitions
    required_fields = (
        "name",
        "description",
        "command",
        "examples"
    )

    for item in available_commands:

        if not isinstance(item, dict):
            return []

        if not all(field in item for field in required_fields):
            return []

        for field in ("name", "description", "command"):
            if not isinstance(item[field], str) or not item[field].strip():
                return []

        if not isinstance(item["examples"], list):
            return []

        if not all(
            isinstance(example, str) and example.strip()
            for example in item["examples"]
        ):
            return []

    # Prepare command documents
    documents = []

    for item in available_commands:
        command_text = " ".join([
            item["name"],
            item["description"],
            " ".join(item["examples"])
        ])

        documents.append(command_text)

    documents.append(user_instruction)

    # Calculate TF-IDF similarity
    try:
        vectorizer = TfidfVectorizer(
            lowercase=True,
            ngram_range=(1, 2)
        )

        tfidf_matrix = vectorizer.fit_transform(documents)

        user_vector = tfidf_matrix[-1]
        command_vectors = tfidf_matrix[:-1]

        similarity_scores = cosine_similarity(
            user_vector,
            command_vectors
        )[0]

    except ValueError:
        return []

    # Prepare results
    results = []

    for item, score in zip(available_commands, similarity_scores):

        score = float(score)

        if not math.isfinite(score):
            score = 0.0

        score = max(0.0, min(1.0, score))

        results.append({
            "command_name": item["name"],
            "command": item["command"],
            "similarity_score": round(score, 4)
        })

    # Sort results
    results.sort(
        key=lambda result: result["similarity_score"],
        reverse=True
    )

    return results
