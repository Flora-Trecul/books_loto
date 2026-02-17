from .values import MONTHS_LETTERS, LETTERS_VALUES, DIFFICULTY_COEFFS
import unicodedata

def replace_empty_data(text):
    if text == '':
        text = 'X'

    return text


def check_special_cases(title, first_name, last_name):
    title, first_name, last_name = [replace_empty_data(x) for x in [title, first_name, last_name]]
    
    if 'tome  :' in title:
        strip_index = title.index(':') + 2
        title = title[strip_index:]
        title = title.capitalize()
    elif 'tome' in title:
        title = [title, 'X']
        
    if (first_name == 'X') != (last_name == 'X'):
        first_name = last_name = [first_name, last_name]
    
    return (title, first_name, last_name)
    

def clean_text(text):
    particules = ['de ', 'des ', 'du', 'd\'', 'la ', 'le ', 'l\'', 'les ', 'van ', 'un ', 'une ']
    
    if len(text) > 1:
        text = ''.join([char for char in text if not char.isdigit()])

        if len(text) > 1 :
            text = text.lower()
            
            for p in particules:
                text = text.replace(p, '')
            
            text = text.strip().capitalize()

    return text


def normalize_accented_letters(text):
    if not text:
        return ''
    
    normalized_text = unicodedata.normalize('NFD', text)
    return "".join(c for c in normalized_text if unicodedata.category(c) != 'Mn')


def get_initials(title_final, first_name_final, last_name_final):
    
    def initial(element):
        if isinstance(element, list):
            return [normalize_accented_letters(string[:1]) for string in element]
        else:
            return normalize_accented_letters(element[:1])

    return initial(title_final), initial(first_name_final), initial(last_name_final)


def check_bonus(title_initial, first_name_initial, last_name_initial):
    all_initials = list(title_initial) + list(first_name_initial) + list(last_name_initial)
    
    bonus = max([all_initials.count(lettre) for lettre in all_initials])

    return bonus


def check_month_points(month, all_letters, letters_difficulties):
    month_letters = MONTHS_LETTERS[month]
    common_letters = set(month_letters) & all_letters

    month_bonus = {}

    if common_letters:
        for letter in common_letters:
            letter_difficulty = letters_difficulties.get(letter)
            difficulty_score = DIFFICULTY_COEFFS[letter_difficulty]
            month_bonus[letter] = int(difficulty_score)

    return month_bonus


def check_reading_months(all_letters, months_letters):
    reading_months = {}

    for letter in all_letters:
        month = months_letters.get(letter)
        reading_months[letter] = month
    
    return reading_months


def create_book_dict(title_initial, first_name_initial, last_name_initial, full_title, month, bonus, letters_difficulties, months_letters):
    author_letters = set(first_name_initial) | set(last_name_initial)
    all_letters = author_letters | set(title_initial)

    my_book = {
        'livre': full_title,
        'mois': month,
        'titre': title_initial, 
        'prénom': first_name_initial, 
        'nom': last_name_initial,
        'auteur': author_letters,
        'lettre': all_letters,
        'bonus': bonus,
        'bonus_mois': check_month_points(month, all_letters, letters_difficulties) if month else check_reading_months(all_letters, months_letters),
    }
    
    return my_book


def create_full_book(full_title, title, first_name, last_name, month, letters_difficulties, months_letters):
    title_cleaned, first_name_cleaned, last_name_cleaned = [clean_text(x) for x in [title, first_name, last_name]]
    title_final, first_name_final, last_name_final = check_special_cases(title_cleaned, first_name_cleaned, last_name_cleaned)
    
    title_initial, first_name_initial, last_name_initial = get_initials(title_final, first_name_final, last_name_final)
    bonus = check_bonus(title_initial, first_name_initial, last_name_initial)
    
    my_book = create_book_dict(title_initial, first_name_initial, last_name_initial, full_title, month, bonus, letters_difficulties, months_letters)
    
    return my_book


def get_letters_difficulties():
    letters_difficulties = {
        letter: difficulty
        for difficulty, letters in LETTERS_VALUES.items()
        for letter in letters
    }

    return letters_difficulties


def get_months_letters():
    months_letters = {
        letter: month 
        for month, letters in MONTHS_LETTERS.items() 
        for letter in letters
    }

    return months_letters


def display_library_scores(library):
    for book in library:
        bonus_2_3 = ''
        month_bonus = ''

        if book['bonus'] == 2:
            bonus_2_3 = ' || x 2'
        elif book['bonus'] == 3:
            bonus_2_3 = ' || x 3'
        
        if book['bonus_mois']:
            for letter, value in book['bonus_mois'].items():
                month_bonus += f' || {letter} : {value}'

        print(f'   • {book['livre']}{bonus_2_3}{month_bonus}')


def create_library(my_books):
    library = []

    letters_difficulties = get_letters_difficulties()
    months_letters = get_months_letters()
    
    for book in my_books:
        title, first_name, last_name, month = book
        
        full_title = f'{title} - {first_name} {last_name}'
        
        my_book = create_full_book(full_title, title, first_name, last_name, month, letters_difficulties, months_letters)
        
        library.append(my_book)
    
    return library
