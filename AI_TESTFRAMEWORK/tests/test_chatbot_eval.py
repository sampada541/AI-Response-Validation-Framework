import json
from utils.ai_interaction import get_ai_response
from utils.validation import keyword_validation

with open("data/eval_dataset.json") as f:
    evals = json.load(f)

def test_ai_responses():

    for eval_case in evals:

        prompt = eval_case["prompt"]
        keywords = eval_case["expected_keywords"]

        pass_count = 0
        runs = 3

        for i in range(runs):

            response = get_ai_response(prompt)

            if keyword_validation(response, keywords):
                pass_count += 1

        assert pass_count >= 2