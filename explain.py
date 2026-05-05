def explain_vendor_choice(category, vendors):

    if not vendors:
        return f"No vendors found for {category}"

    best = vendors[0]

    return (
        f"Selected best {category} vendor (ID {best['vendor_id']}) "
        f"due to high rating ({best['rating']}) and good price fit."
    )