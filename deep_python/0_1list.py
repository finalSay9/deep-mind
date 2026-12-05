transactions = [
    ["TX001", 500, "SUCCESS"],
    ["TX002", 1000, "FAILED"],
    ["TX003", 2000, "SUCCESS"],
    ["TX004", 3000, "FAILED"]
]

successfull = list(filter(lambda success: success if success == "SUCCESS", transactions))

