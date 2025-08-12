def word_count(text):
    text_split = text.split()
    return len(text_split)


def word_count_char(text):
    wc_dict = {}
    lowercase = text.lower()
    for char in lowercase:
        if char not in wc_dict:
            wc_dict[char] = 1
        else:
            wc_dict[char] += 1
    return wc_dict


def sort_word(item):
    return item["num"]

def dict_list(wc_dict):
    wc_list = []
    
    for char, num in wc_dict.items():
        small_dict = {"char": char, "num": num}
        wc_list.append(small_dict)
        
    wc_list.sort(reverse=True, key=sort_word)
    return wc_list
