def convert_to_kgs(lbs):
    kgs = lbs * 0.453592
    kgs_str = f"{kgs:.2f}"

    pound_words = "pound" if lbs == 1 else "pounds"
    kg_words = "kilogram" if kgs_str == "1.00" else "kilograms"

    return f"{lbs} {pound_words} equals {kgs_str} {kg_words}."

print(convert_to_kgs(5))