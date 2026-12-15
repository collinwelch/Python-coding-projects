# The following is a word counter program that counts the number of words, characters, 
# and sentences in a given text inputted by the user

# main function includes the user input for a paragraph of text and the function count() 
def main():
    paragraph = str(input('Enter a paragraph: '))
    count(paragraph)

# count() function takes user inputted paragraph as a parameter
def count(paragraph):

    words = paragraph.split() # splits paragraph into a list, dividing each word into an item

    character_count = len(paragraph) # counts the total characters
    word_count = len(words) # counts the total words 

    sentence_count = paragraph.count('.') # counts the total sentences by counting each time there's an end punctuation
    sentence_count2 = paragraph.count('!')
    sentence_count3 = paragraph.count('?')

    sentence_count_num = sentence_count + sentence_count2 + sentence_count3 # adds total sentence count

    print(f'Character count: {character_count}') # prints total characters, words, and sentences
    print(f'Word count: {word_count}')
    print(f'Sentence count: {sentence_count_num}')

main()
