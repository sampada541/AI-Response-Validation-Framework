def keyword_validation(response, expected_keywords):

    found = 0

    for keyword in expected_keywords:
        if keyword.lower() in response.lower():
            found += 1

    coverage = found / len(expected_keywords)

    return coverage >= 0.6