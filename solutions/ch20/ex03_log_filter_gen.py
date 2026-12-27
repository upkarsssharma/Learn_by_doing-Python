def only_errors(lines):
    for line in lines:
        if "ERROR" in line:
            yield line

logs = ["INFO ok", "ERROR db down", "INFO retry", "ERROR timeout"]
print(list(only_errors(logs)))
