import json
import time


def evaluate_code(model_name, test_results):
    total = len(test_results)
    passed = sum(test_results)

    accuracy = (passed / total) * 100

    return {
        "model": model_name,
        "accuracy": accuracy,
        "passed_tests": passed,
        "total_tests": total
    }


models = {
    "Model A": [True, True, False, True],
    "Model B": [True, False, False, True]
}


results = []

for model, tests in models.items():
    start = time.time()

    evaluation = evaluate_code(model, tests)
    evaluation["runtime"] = round(time.time() - start, 5)

    results.append(evaluation)


with open("results.json", "w") as file:
    json.dump(results, file, indent=4)


print("Evaluation completed")
