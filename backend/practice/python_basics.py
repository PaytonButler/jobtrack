# def find_duplicates(numbers):
#   seen = set()
#   dupeList = set()
#   for num in numbers:
#     if num in seen:
#       dupeList.add(num)
#     else:
#       seen.add(num)

#   return dupeList

# numbers = [1, -2, 3, 4, 1, 6, 6]
# print(find_duplicates(numbers))




# def count_words(text):
#   split_text = text.split()
#   word_count = len(split_text)
#   print(word_count)


# count_words("Hello, and welcome to my world")


# def most_common_word(text):
#   split_text = text.lower().split()

#   seen = {}

#   for word in split_text:
#     word = word.strip(".,!?")

#     if word not in seen:
#       seen[word] = 1
#     else:
#       seen[word] += 1

#   return max(seen, key=seen.get)


# print(most_common_word("Hi my name is dan, and I am the same dan that went to the store. I am please to meet you all."))


