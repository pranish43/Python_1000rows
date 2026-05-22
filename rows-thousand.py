import re

INPUT_FILE = "input.txt"
OUTPUT_FILE = "output.txt"

TOTAL_DETAIL_ROWS = 1000


def is_detail_row(line):
    """
    A detail row must have at least 3 pipe-delimited columns.
    The value after the second pipe must be:
    XXA + 11 digits
    or
    XXP + 11 digits
    """

    columns = line.rstrip("\n").split("|")

    if len(columns) < 3:
        return False

    code = columns[2].strip()

    return bool(re.fullmatch(r"(XXA|XXP)\d{11}", code))


def increment_xx_code(value, index):
    """
    Keeps XXA/XXP same.
    Keeps exactly 11 digits after it.
    """

    value = value.strip()

    prefix = value[:3]
    number_part = value[3:]

    if prefix not in ["XXA", "XXP"]:
        raise ValueError(f"Invalid prefix: {prefix}")

    if len(number_part) != 11 or not number_part.isdigit():
        raise ValueError(f"Expected XXA/XXP followed by 11 digits, got: {value}")

    start_number = int(number_part)
    new_number = start_number + index

    return prefix + str(new_number).zfill(11)


with open(INPUT_FILE, "r", encoding="utf-8") as file:
    lines = file.readlines()

# Find all detail rows
detail_rows = [line for line in lines if is_detail_row(line)]

if not detail_rows:
    raise ValueError("No valid detail row found. Expected column 3 to look like XXA00000000123 or XXP00000000123.")

# Use the first valid detail row as template
detail_template = detail_rows[0]
original_pipe_count = detail_template.count("|")

new_detail_rows = []

for i in range(TOTAL_DETAIL_ROWS):
    row = detail_template.rstrip("\n")
    columns = row.split("|")

    # Change value after first pipe
    columns[1] = f"TESTNAME{i + 1:06d}"

    # Change value after second pipe
    columns[2] = increment_xx_code(columns[2], i)

    new_row = "|".join(columns) + "\n"

    if new_row.count("|") != original_pipe_count:
        raise ValueError(f"Pipe count changed on generated row {i + 1}")

    new_detail_rows.append(new_row)

output_lines = []
detail_rows_added = False

for line in lines:
    if is_detail_row(line):
        if not detail_rows_added:
            output_lines.extend(new_detail_rows)
            detail_rows_added = True

        # Skip original detail rows
        continue

    # Keep header/trailer/non-detail rows unchanged
    output_lines.append(line)

with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
    file.writelines(output_lines)

print(f"Created {OUTPUT_FILE}")
print(f"Generated {TOTAL_DETAIL_ROWS} detail rows.")
print("Header/trailer/non-detail rows were not changed.")
print("Pipe count was preserved.")
