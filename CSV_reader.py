def read_csv(filename):
    result = []
    with open(filename, "r") as f:
        lines = f.readlines()
        headers = lines[0].strip().split(",")
        for line in lines[1:]:
            values = line.strip().split(",")
            row = {}
            for i in range(len(headers)):
                row[headers[i]] = values[i]
            result.append(row)
    return result

print(read_csv("students.csv"))