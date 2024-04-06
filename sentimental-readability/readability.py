def main()
    text = get_string("Text: ")

    letters = count_letters(text)
    words = count_words(text)
    sentences = count_sentences(text)

    L = (letters / words) * 100.0
    S = (sentences / words) * 100.0

    index = round(0.0588 * L - 0.296 * S - 15.8)



main()
