"""Apply a simple rule to fictional data; this is not a trained AI model."""

equipment_id = "unit-7"
temperature_c = 60 + 8.5
review_limit_c = 70.0
has_reading = True

is_above_review_limit = temperature_c >= review_limit_c

if not has_reading:
    result = "send for review because the reading is missing"
elif is_above_review_limit:
    result = "send for review because the reading reached the example limit"
else:
    result = "keep the reading for later analysis"

print(f"{equipment_id}: {result}.")
