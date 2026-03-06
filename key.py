def key(user_query, marketing_keywords_dictionary):
    word_set = set(marketing_keywords_dictionary)
    memo = {}

    def dfs(start):
        if start in memo:
            return memo[start]

        if start == len(user_query):
            return [""]

        sentences = []

        for end in range(start + 1, len(user_query) + 1):
            word = user_query[start:end]
            if word in word_set:
                rest = dfs(end)
                for r in rest:
                    if r:
                        sentences.append(word + " " + r)
                    else:
                        sentences.append(word)

        memo[start] = sentences
        return sentences

    return dfs(0)


# -------- Example 3 --------
user_query = "everesthikingtrail"
marketing_keywords_dictionary = [
    "everest",
    "hiking",
    "trek"
]

result = key(user_query, marketing_keywords_dictionary)
print(result)