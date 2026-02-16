from .grids import my_grids
from .values import DIFFICULTY_COEFFS
from .library import display_library_scores


def letter_matches(cell, book):
    if isinstance(cell, dict):
        for key, cell_values in cell.items():
            
            book_values = book.get(key)
            
            if any(value in cell_values for value in book_values):
                return True
            
    return False


def get_possible_validations(library, grid):
    possible_validations = {}
    
    for book in library:
        book_name = book['livre']
        compatible_cells = []
        
        for r, row in enumerate(grid):
            for c, cell in enumerate(row):
                if letter_matches(cell, book):
                    compatible_cells.append(((r, c), cell))
        
        if compatible_cells:
            possible_validations[book_name] = compatible_cells

    return possible_validations


def solve_validation_conflicts(possible_validations):
    final_validations = {}
    validated_cells = set()

    sorted_books = sorted(possible_validations.items(), key = lambda x: len(x[1]))

    for book_name, choices in sorted_books:
        for coordinates, cell_content in choices:
            if coordinates not in validated_cells:
                final_validations[book_name] = cell_content
                validated_cells.add(coordinates)
                break
    
    return final_validations, validated_cells


def get_books_score(validations, library, grid_coeff):
    books_score = 0

    for book_name in validations.keys():
        book = next(book for book in library if book['livre'] == book_name)
        book_points = (book.get('bonus') * grid_coeff)

        month_bonus = book.get('bonus_mois')
        if month_bonus:
            first_value = next(iter(month_bonus.values()))

            if isinstance(first_value, int):
                for bonus in month_bonus.values():
                    book_points += bonus

        books_score += book_points
    
    return books_score


def get_grid_bonus_points(grid_coeff, validations, grid_data, validated_cells):
    full_grid_bonus = grid_coeff * 3 if len(validations) == 15 else 0

    lines_bonus = 0

    for cell_y, line in enumerate(grid_data):
        cells_to_fill = [cell_x for cell_x, cell in enumerate(line) if cell is not None]

        full_line = all((cell_y, cell_x) in validated_cells for cell_x in cells_to_fill)

        if full_line:
            lines_bonus += grid_coeff

    grid_bonus = full_grid_bonus + lines_bonus

    return grid_bonus


def get_missing_cells(grid_data, validated_cells):
    missing_cells = []

    for cell_y, line in enumerate(grid_data):
        for cell_x, cell in enumerate(line):
            if cell is not None and (cell_y, cell_x) not in validated_cells:
                missing_cells.append(cell)

    return missing_cells


def get_grid_score(library, grid):
    grid_data = grid['grille']
    grid_coeff = DIFFICULTY_COEFFS.get(grid['difficulté'])

    possible_validations = get_possible_validations(library, grid_data)
    validations, validated_cells = solve_validation_conflicts(possible_validations)
    missing_cells = get_missing_cells(grid_data, validated_cells)

    books_score = get_books_score(validations, library, grid_coeff)
    grid_bonus = get_grid_bonus_points(grid_coeff, validations, grid_data, validated_cells)
    score = books_score + grid_bonus

    return validations, score, validated_cells, missing_cells


def get_best_grid(library):
    results = {}
     
    for grid_name, grid in my_grids.items():
        results[grid_name] = get_grid_score(library, grid)

    score_max = max(item[1] for item in results.values())
     
    winner_grids = []
    for name, (validations, score, validated_cells, missing_cells) in results.items():
        if score == score_max:
            winner_grids.append({
                'nom_grille': name,
                'url': my_grids[name]['url'],
                'score': score,
                'difficulté': my_grids[name]['difficulté'],
                'validations': validations,
                'cases_validées': validated_cells,
                'cases_manquantes': missing_cells,
            })

    return winner_grids, score_max


def get_all_best_grids(library):
    remaining_books = library.copy()
    all_winners = []
    
    while True:
        current_winners, score_max = get_best_grid(remaining_books)
        all_winners.extend(current_winners)

        validations = current_winners[0]['validations']
        if len(validations) == 15:
            used_books = set(validations.keys())
            remaining_books = [book for book in remaining_books if book['livre'] not in used_books]
            continue
        else:
            break
    
    return all_winners, score_max



def display_reading_suggestions(grid, to_read_pile):
    missing_cells = grid['cases_manquantes']

    if missing_cells:
        print('\n---------- SUGGESTIONS DE LECTURE ----------')

        for cell in missing_cells:
            key, letter = next(iter(cell.items()))
            print(f'\nCONSIGNE : {key.upper()} {letter}')

            cell_suggestions = []
            for book in to_read_pile:
                if set(letter) & set(book.get(key)):
                    cell_suggestions.append(book)
            
            if cell_suggestions:
                display_library_scores(cell_suggestions)
            else:
                print('   Aucun livre ne valide cette consigne.')


def display_best_grids(library, to_read_pile):
    winner_grids, score_max = get_all_best_grids(library)

    print('\n---------- MEILLEURE(S) GRILLE(S) ----------\n')
    print('Score :', score_max, 'points')

    for grid in winner_grids:
        print(f'\n {grid['nom_grille']} ({grid['difficulté']})')
        for book, cell in grid['validations'].items():
            for key, letter in cell.items():
                print(f'   • {book} → {key.capitalize()} {letter}')

        display_reading_suggestions(grid, to_read_pile)