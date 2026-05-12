# Тесты для BooksCollector

## Реализованные тесты (22 теста)

### add_new_book (6 тестов)
- test_add_new_book_add_two_books
- test_add_new_book_name_40_characters
- test_add_new_book_name_41_characters
- test_add_new_book_empty_name
- test_add_new_book_duplicate
- test_add_new_book_has_empty_genre

### set_book_genre (3 теста)
- test_set_book_genre_success
- test_set_book_genre_book_not_exist
- test_set_book_genre_invalid_genre

### get_book_genre (2 теста)
- test_get_book_genre_existing_book
- test_get_book_genre_not_existing_book

### get_books_with_specific_genre (2 теста)
- test_get_books_with_specific_genre
- test_get_books_with_specific_genre_no_books

### get_books_for_children (2 теста)
- test_get_books_for_children_no_age_rating
- test_get_books_for_children_empty_dict

### add_book_in_favorites (3 теста)
- test_add_book_in_favorites_success
- test_add_book_in_favorites_book_not_exist
- test_add_book_in_favorites_duplicate

### delete_book_from_favorites (2 теста)
- test_delete_book_from_favorites_success
- test_delete_book_from_favorites_book_not_in_favorites

### get_list_of_favorites_books (2 теста)
- test_get_list_of_favorites_books_returns_list
- test_get_list_of_favorites_books_after_several_adds

## Запуск тестов
```bash
pytest -v tests.py
