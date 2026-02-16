from src.loto import display_best_grids
from src.library import create_library, display_library_scores
from src.books import my_books, to_read_books


def main(my_books, to_read_books):
	if my_books:
		library = create_library(my_books)
		to_read_pile = create_library(to_read_books)

		print('\n----------- LISTE DE LIVRES -----------\n')
		display_library_scores(library)
		display_best_grids(library, to_read_pile)
	else:
		library = create_library(to_read_books)

		print('\n----------- LISTE DE LIVRES -----------\n')
		display_library_scores(library)
		display_best_grids(library, library)


main(my_books, to_read_books)