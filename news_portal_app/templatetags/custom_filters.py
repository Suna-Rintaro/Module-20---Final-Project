from django import template
register = template.Library()

BAD_WORDS=['затраты','встреча','говорить']

@register.filter(name='censor')
def censor(value):
    words = value.split(' ')
    result = []
    for word in words:
        n_left=len(word)-len(word.lstrip('".,!?;:')) #кол-во знаков слева
        clean_word = word.strip('".,!?;:')
        if clean_word.lower() in BAD_WORDS:
            # замена
            first = clean_word[0]
            stars = '*' * (len(clean_word) - 1)
            new_word = first + stars
            # вернуть знаки препинания на место
            if n_left:
                result.append(word[0:n_left] + new_word + word[n_left+len(new_word):])
            else:
                result.append(new_word + word[len(new_word):])
        else:
            result.append(word)
    return ' '.join(result)
