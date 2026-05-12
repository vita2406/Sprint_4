from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.get_books_genre()) == 2

    def test_add_new_book_name_40_characters(self):
        collector = BooksCollector()
        long_name = "A" * 40
        collector.add_new_book(long_name)
        assert long_name in collector.get_books_genre()

    def test_add_new_book_name_41_characters(self):
        collector = BooksCollector()
        long_name = "A" * 41
        collector.add_new_book(long_name)
        assert long_name not in collector.get_books_genre()

    def test_add_new_book_empty_name(self):
        collector = BooksCollector()
        collector.add_new_book("")
        assert collector.get_books_genre() == {}

    def test_add_new_book_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book("Война и мир")
        collector.add_new_book("Война и мир")
        assert len(collector.get_books_genre()) == 1

    def test_add_new_book_has_empty_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Мастер и Маргарита")
        assert collector.get_book_genre("Мастер и Маргарита") == ""

    def test_set_book_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book("Морфий")
        collector.set_book_genre("Морфий", "Ужасы")
        assert collector.get_book_genre("Морфий") == "Ужасы"

    def test_set_book_genre_book_not_exist(self):
        collector = BooksCollector()
        collector.set_book_genre("Несуществующая книга", "Фантастика")
        assert "Несуществующая книга" not in collector.get_books_genre()

    def test_set_book_genre_invalid_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.set_book_genre("Книга", "Роман")
        assert collector.get_book_genre("Книга") == ""

    def test_get_book_genre_existing_book(self):
        collector = BooksCollector()
        collector.add_new_book("Дюна")
        collector.set_book_genre("Дюна", "Фантастика")
        assert collector.get_book_genre("Дюна") == "Фантастика"

    def test_get_book_genre_not_existing_book(self):
        collector = BooksCollector()
        assert collector.get_book_genre("Нет такой книги") is None

    def test_get_books_with_specific_genre(self):
        collector = BooksCollector()
        collector.add_new_book("Шерлок Холмс")
        collector.add_new_book("Убийство в Восточном экспрессе")
        collector.add_new_book("Властелин колец")
        collector.set_book_genre("Шерлок Холмс", "Детективы")
        collector.set_book_genre("Убийство в Восточном экспрессе", "Детективы")
        collector.set_book_genre("Властелин колец", "Фантастика")
        detective_books = collector.get_books_with_specific_genre("Детективы")
        assert len(detective_books) == 2

    def test_get_books_with_specific_genre_no_books(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.set_book_genre("Книга", "Комедии")
        assert collector.get_books_with_specific_genre("Ужасы") == []

    def test_get_books_for_children_no_age_rating(self):
        collector = BooksCollector()
        collector.add_new_book("Шрек")
        collector.add_new_book("Кошмар на улице Вязов")
        collector.set_book_genre("Шрек", "Мультфильмы")
        collector.set_book_genre("Кошмар на улице Вязов", "Ужасы")
        children_books = collector.get_books_for_children()
        assert "Шрек" in children_books
        assert "Кошмар на улице Вязов" not in children_books

    def test_get_books_for_children_empty_dict(self):
        collector = BooksCollector()
        assert collector.get_books_for_children() == []

    def test_add_book_in_favorites_success(self):
        collector = BooksCollector()
        collector.add_new_book("Три товарища")
        collector.add_book_in_favorites("Три товарища")
        assert "Три товарища" in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_book_not_exist(self):
        collector = BooksCollector()
        collector.add_book_in_favorites("Нет такой книги")
        assert collector.get_list_of_favorites_books() == []

    def test_add_book_in_favorites_duplicate(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.add_book_in_favorites("Книга")
        collector.add_book_in_favorites("Книга")
        assert len(collector.get_list_of_favorites_books()) == 1

    def test_delete_book_from_favorites_success(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.add_book_in_favorites("Книга")
        collector.delete_book_from_favorites("Книга")
        assert collector.get_list_of_favorites_books() == []

    def test_delete_book_from_favorites_book_not_in_favorites(self):
        collector = BooksCollector()
        collector.add_new_book("Книга")
        collector.delete_book_from_favorites("Книга")
        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books_returns_list(self):
        collector = BooksCollector()
        assert isinstance(collector.get_list_of_favorites_books(), list)

    def test_get_list_of_favorites_books_after_several_adds(self):
        collector = BooksCollector()
        books = ["Книга 1", "Книга 2", "Книга 3"]
        for book in books:
            collector.add_new_book(book)
            collector.add_book_in_favorites(book)
        favorites = collector.get_list_of_favorites_books()
        assert len(favorites) == 3
