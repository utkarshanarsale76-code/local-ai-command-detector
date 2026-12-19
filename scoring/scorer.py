
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_command_scores(user_instruction, available_commands):
    """
    Calculate similarity scores between user instruction
    and available YAML command definitions.
    """

    if not user_instruction.strip():
        return []

    if not available_commands:
        return []

    documents = []

    for item in available_commands:
        command_text = " ".join([
            item["name"],
            item["description"],
            " ".join(item["examples"])
        ])

        documents.append(command_text)

    documents.append(user_instruction)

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

    results = []

    for item, score in zip(
        available_commands,
        similarity_scores
    ):
        results.append({
            "command_name": item["name"],
            "command": item["command"],
            "similarity_score": round(float(score), 4)
        })

    results.sort(
        key=lambda result: result["similarity_score"],
        reverse=True
    )

    return results
