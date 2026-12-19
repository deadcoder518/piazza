allowed_topics = ["Politics", "Health", "Sport", "Tech"]

def validate_new_post_topics(proposed_topics: list[str]) -> bool:
    for topic in proposed_topics:
        if topic not in allowed_topics:
            return False
    return True