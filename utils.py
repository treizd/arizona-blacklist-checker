def remove_empty(lines: list):
    normalized_lines = []

    for line in lines:
        line = line.replace('\u200b', "")
        if line:
            normalized_lines.append(line)

    return normalized_lines