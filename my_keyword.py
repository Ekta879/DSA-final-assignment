def keyword(user_query, marketing_keywords_dictionary):
    word_set = set(marketing_keywords_dictionary)
    memo = {}

    def dfs(start):
        if start in memo:
            return memo[start]

        if start == len(user_query):
            return [""]

        result = []

        for end in range(start + 1, len(user_query) + 1):
            word = user_query[start:end]
            if word in word_set:
                sub = dfs(end)
                for s in sub:
                    if s == "":
                        result.append(word)
                    else:
                        result.append(word + " " + s)

        memo[start] = result
        return result

    return dfs(0)


# -------- Example 2 --------
user_query = "visitkathmandunepal"
marketing_keywords_dictionary = ["visit", "kathmandu", "nepal", "visitkathmandu", "kathmandunepal"]

print(keyword(user_query, marketing_keywords_dictionary))
