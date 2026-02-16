from .values import MONTHS_LETTERS


PARTICLES = ['le', 'la', 'du', 'de', 'des', 'de la', 'van', 'of', 'da']


AUTHORS_DOUBLE_LAST_NAME = {
    'Marion Zimmer Bradley': ('Marion', 'Zimmer Bradley'),
    'Mary Higgins Clark': ('Mary', 'Higgins Clark'),
    'Valentine Stergann Lalande': ('Valentine', 'Stergann Lalande'),
}


def split_author_name(author):
    splits = author.split()

    if author.title() in AUTHORS_DOUBLE_LAST_NAME.keys():
        return AUTHORS_DOUBLE_LAST_NAME[author]
    elif len(splits) == 1:
        if author.lower() == 'anonyme':
            return 'X', ''
        else:
            return author, ''
    elif len(splits) > 3:
        if not splits[1] in PARTICLES and not splits[-2] in PARTICLES:
            initial_found = False
            for i in range(1, len(splits)):
                split = splits[i]

                if len(split) == 2 and split.endswith('.'):
                    if not initial_found:
                        initial_found = True
                    continue
                else:
                    if initial_found:
                        return splits[0], split

            if not initial_found:
                print(f'Cas particulier : {author} - Nom de famille retenu : {splits[-1]}')
                print('Ajoutez l\'auteur aux exceptions si nécessaire (fichier books.py → AUTHORS_DOUBLE_LAST_NAME')
    else:
        return splits[0], splits[-1]


def get_books_from_txt_file(file_name):
    books_list = []
    month = ''
    
    file_path = f'src/data/{file_name}'
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = [l.strip() for l in f.read().splitlines() if l.strip()]
    
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.lower() in MONTHS_LETTERS.keys():
            month = line.lower()
            i += 1
        else:
            title = lines[i]

            author = lines[i + 1]
            first_name, last_name = split_author_name(author)
            
            books_list.append((title, first_name, last_name, month))

            i += 2

    return books_list


to_read_books = get_books_from_txt_file('to_read_books.txt')

my_books = get_books_from_txt_file('my_books.txt')
