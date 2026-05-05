def estimate_budget(total):

    return {
        "Venue": int(total * 0.4),
        "Catering": int(total * 0.3),
        "Decoration": int(total * 0.15),
        "Others": int(total * 0.15)
    }