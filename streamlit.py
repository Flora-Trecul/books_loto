import streamlit as st
from datetime import datetime
from src.books import my_books, to_read_books
from src.loto import get_all_best_grids
from src.library import create_library
from src.values import MONTHS_LETTERS


def display_library_scores(books_list):
    for book in books_list:
        bonus_2_3 = ''
        month_bonus = ''

        if book['bonus'] == 2:
            bonus_2_3 = ' || x 2'
        elif book['bonus'] == 3:
            bonus_2_3 = ' || x 3'
        
        if book['bonus_mois']:
            for letter, value in book['bonus_mois'].items():
                month_bonus += f' || {letter} : {value}'
 
        book_infos = f'   • {book['livre']}{bonus_2_3}{month_bonus}'

        st.write(book_infos)


def filter_books():
    letter = st.session_state.letters_slider

    if letter == 'Toutes':
        st.session_state.filtered_books = to_read_pile
    else:
        st.session_state.filtered_books = [
            book for book in to_read_pile
            if letter in book['lettre']
        ]


def display_reading_suggestions(grid, books_list):
    missing_cells = grid['cases_manquantes']

    if missing_cells:
        st.header('📚 Suggestions de lectures', text_alignment="center")

        for cell in missing_cells:
            key, letter = next(iter(cell.items()))
            st.write('')
            st.markdown(f'\n__CONSIGNE : {key.upper()} {letter}__')

            cell_suggestions = []
            for book in books_list:
                if set(letter) & set(book.get(key)):
                    cell_suggestions.append(book)
            
            if cell_suggestions:
                display_library_scores(cell_suggestions)
            else:
                st.write('   Aucun livre ne valide cette consigne.')


def display_best_grids():
    if st.session_state.best_grids is not None:
        winner_grids, score_max = st.session_state.best_grids

        st.write('')

        for grid in winner_grids:
            st.image(grid['url'])
            st.markdown(f'#### __Score : {grid['score']} points__', text_alignment="center")
            st.write('')

            for book, cell in grid['validations'].items():
                for key, letter in cell.items():
                    st.write(f'   • {book} → {key.capitalize()} {letter}')
            
            st.divider()
            st.write('')
            display_reading_suggestions(grid, to_read_pile)


st.set_page_config('Loto littéraire', layout = 'wide')


if my_books:
    library = create_library(my_books)
    to_read_pile = create_library(to_read_books)
else:
    library = create_library(to_read_books)
    to_read_pile = library.copy()


if 'filtered_books' not in st.session_state:
    st.session_state.filtered_books = to_read_pile

if 'best_grids' not in st.session_state:
    st.session_state.best_grids = None

st.title('Bienvenue dans mon loto littéraire !', text_alignment="center")

col1, col2, col3 = st.columns(3)

with col2:

    st.write('')

    st.image('https://images.icon-icons.com/567/PNG/512/bookshelf_icon-icons.com_54414.png')

    st.write('')

    st.link_button('Voir le challenge sur Booknode', 'https://forum.booknode.com/viewtopic.php?t=319334', width='stretch')

st.markdown("#### Remplissez les fichiers 'my_books.txt' et 'to_read_books.txt' dans le dossier src/data.", text_alignment="center")
st.markdown("#### Puis relancez le streamlit pour trouver la ou les meilleure(s) grille(s) associée(s) à vos livres !", text_alignment="center")

st.divider()

st.write('')


with st.sidebar:
    st.header('Principe du loto', text_alignment = 'center')

    'Un livre est associé à 3 lettres :'
    "- la première lettre du titre"
    "- les initiales de l'auteur (prénom + nom)"

    'Il existe 16 grilles de loto, de différentes difficultés, avec 15 consignes dans chaque grille.'
    'Exemple de consigne : Lire un livre dont le titre commence par la lettre C.'

    st.markdown('__Le but est de lire des livres validant les consignes, afin de compléter des grilles.__')

    st.header('Cas particuliers', text_alignment = 'center')

    '- Pour les séries, on ne compte que le titre du tome, pas celui de la série'
    "- Si le tome n'a pas de titre spécifique, on utilise soit le titre de la série, soit la lettre X"
    '- Les articles ne comptent pas (Les Monstres → lettre M)'
    '- Idem pour les particules des auteurs (van, de, etc.)'
    "- S'il n'y a pas d'auteur, ou si l'auteur a un seul nom, on utilise la lettre X"
    '- Les chiffres ne comptent pas. Si le titre ne comporte que des chiffres (exemple : 1984) on utilise la lettre X'

    st.header('Calcul du score', text_alignment = 'center')

    '- 1 consigne validée = points selon la difficulté de la grille'
    '- Bonus multiplicateur (voir ci-dessous)'
    '- Points supplémentaires (selon difficulté) pour chaque ligne et chaque grille validées'
    '- Bonus lettres du mois = points supplémentaires si le livre valide une des deux lettres du mois'

    ''
    'Bonus multiplicateur : si le livre a plusieurs fois la même lettre, les points pour la consigne sont multipliés par 2 ou 3'
    "- Exemple de lettre compte double : double R avec l'auteur Rick Riordan"
    '- Exemple de lettre compte triple : triple M avec le livre Les Monstres de Maud Mayeras'


col1, col2, col3 = st.columns(3)

current_month = list(MONTHS_LETTERS.keys())[(datetime.now().month - 1)]
current_month_letters = MONTHS_LETTERS[current_month]

with col1:
    st.badge(f'Lettres de {current_month} : {current_month_letters[0]} & {current_month_letters[1]}', color = 'blue')
with col2:
    button = st.button('Trouver la meilleure grille pour mes lectures', width = 'stretch')


if button:
    st.snow()
    st.session_state.best_grids = get_all_best_grids(library)


st.write('')

st.write('')

col1, col2 = st.columns(2, gap='medium', border = True)

with col1:
        st.header('📚 Mes livres à lire', text_alignment="center")
        
        letters = ['Toutes', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']

        st.write('')

        st.markdown('__Filtrer les livres par lettre :__')

        st.select_slider('Filtrer les livres par lettre', letters, label_visibility = 'collapsed', key = 'letters_slider', on_change = filter_books)

        st.divider()

        st.write('')

        display_library_scores(st.session_state.filtered_books)


with col2:
    st.header('🏆 Meilleure(s) grille(s)', text_alignment="center")

    st.write('')

    if st.session_state.best_grids is not None:
        display_best_grids()