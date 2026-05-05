from ml_model import predict_price
import random

def negotiation_suggestion(vendor_price, market_price):
    if market_price == 0:
        return "No data"

    diff = ((vendor_price - market_price) / market_price) * 100

    if diff > 30:
        return "Strongly overpriced — negotiate aggressively"
    elif diff > 10:
        return f"Try negotiating around {round(diff,1)}%"
    elif diff > 0:
        return "Slightly high — negotiate a bit"
    else:
        return "Price is fair"


def generate_quotes(vendor_results, event):

    quotes = {}

    event_map = {"wedding": 0, "birthday": 1, "corporate": 2}

    category_map = {
        "venue": 0,
        "catering": 1,
        "decoration": 2,
        "photography": 3
    }

    event_code = event_map.get(event.lower(), 0)

    for category, vendors in vendor_results.items():

        category_quotes = []

        for v in vendors:

            price = v.get("price", 0)
            category_code = category_map.get(category.lower(), 0)

            # guest size
            if event == "wedding":
                guest_size = 300
            elif event == "birthday":
                guest_size = 100
            else:
                guest_size = 200

            # 🔥 CORRECT INDENTATION (VERY IMPORTANT)
            market_price = predict_price(event_code, guest_size, category_code)

            market_price = market_price * random.uniform(0.85, 1.15)

            market_price = max(market_price, price * 0.6)

            # difference
            if market_price == 0:
                diff = 0
                status = "unknown"
            else:
                raw_diff = ((price - market_price) / market_price) * 100
                diff = round(max(0, raw_diff), 1)

                if price > market_price:
                    status = "overpriced"
                else:
                    status = "good deal"

            category_quotes.append({
                "vendor_id": v.get("vendor_id", -1),
                "vendor_price": price,
                "market_estimate": int(market_price),
                "status": status,
                "difference_percent": diff,
                "negotiation": negotiation_suggestion(price, market_price)
            })

        quotes[category] = category_quotes

    return quotes