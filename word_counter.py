def main():
    paragraph = str(input('Enter a paragraph: '))
    count(paragraph)

def count(paragraph):

    words = paragraph.split()

    character_count = len(paragraph)
    word_count = len(words)

    sentence_count = paragraph.count('.')
    sentence_count2 = paragraph.count('!')
    sentence_count3 = paragraph.count('?')

    sentence_count_num = sentence_count + sentence_count2 + sentence_count3

    print(f'Character count: {character_count}')
    print(f'Word count: {word_count}')
    print(f'Sentence count: {sentence_count_num}')

main()