def get_total_words(book_text):

    words = book_text.split()

    return len(words)


def get_character_counts(book_text):

    cc = {}

    for c in list(book_text):
        c_normal = c.lower()
        if c_normal in cc:
            cc[c_normal] += 1
        else:
            cc[c_normal] = 1
    
    return cc

def get_separate_dicts(char_dict):

    ds = []

    for e in char_dict:
        if e.isalpha():
            ds.append({
                "char": e,
                "num": char_dict[e]
            })
    
    ds.sort(key=lambda d: d['num'], reverse=True)

    return ds