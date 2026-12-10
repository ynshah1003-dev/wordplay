class WordPlay:
  def __init__(self,words):
    self.words = words

  def words_with_length(self,length):
    return list(filter(lambda word: len(word) == length, self.words))
  def starts_with(self,char1):
    return list(filter(lambda word:word.startwith(char1), self.words))
  def ends_with(self,char2):
    return list(filter(lambda word: word.endswith(char2), self.words))
  def palindromes(self):
    return list(filter(lambda word: word == word[::-1], self.words))
  def only(self,str1):
    return list(filter(lambda word: set(str1).issuperset(set(word)), self.words))
  def avoids(self,str2):
    return list(filter(lambda word: not any(char in word for char in str2), self.words))
word_list = ['apple','banana','find','dictionary','set','tuple','list','malayalam']
word_play = WordPlay(word_list)

print(word_play.words_with_length(5))
print(word_play.starts_with('a'))
print(word_play.ends_with('d'))
print(word_play.palindromes())
print(word_play.only('bna'))
print(word_play.avoids('amkd'))
