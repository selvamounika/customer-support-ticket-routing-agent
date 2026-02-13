def search_faq(text):

    for k in FAQ:
        if k in text.lower():
            return FAQ[k]

    return "No FAQ found."