def rank_vendors(vendors, budget):

    scored = []

    for v in vendors:

        price = v["price"]
        rating = v["rating"]

        # 🔹 Price score (lower price = better)
        if price <= budget * 0.3:
            price_score = 1
        elif price <= budget * 0.5:
            price_score = 0.7
        else:
            price_score = 0.4

        # 🔹 Rating score
        rating_score = rating / 5

        # 🔥 Balanced scoring
        final_score = (0.5 * rating_score) + (0.5 * price_score)

        v["score"] = round(final_score, 2)
        scored.append(v)

    # 🔥 Sort highest first
    scored = sorted(scored, key=lambda x: x["score"], reverse=True)

    return scored