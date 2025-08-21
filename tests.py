import pytest
from main import BooksCollector

class TestBooksCollector:

    @pytest.mark.parametrize('name', ['', 'Что делать, если ваш кот хочет вас убить!']) 
    def test_add_new_book_add_incorect_lenght_name_error(self, name):
        collector = BooksCollector()
        collector.add_new_book(name)
        assert collector.books_genre == {}

    @pytest.mark.parametrize('genre', ['Фантастика', 'Ужасы', 'Детективы', 'Мультфильмы', 'Комедии'])
    def test_set_book_genre_add_genre_set_correct_genre(self, genre):
        collector = BooksCollector()
        collector.add_new_book('Война и мир')
        collector.set_book_genre('Война и мир', genre)
        assert collector.books_genre.get('Война и мир') in collector.genre

    def test_get_book_genre_existing_book_correct_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        assert collector.get_book_genre('Оно') == collector.books_genre.get('Оно')

    def test_get_books_with_specific_genre_existing_genre_correct_books(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.add_new_book('Шерлок Холмс')
        collector.set_book_genre('Шерлок Холмс', 'Детективы')
        assert collector.get_books_with_specific_genre('Ужасы') == ['Оно']
    
    def test_get_books_genre_get_correct_dictionary(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.add_new_book('Шерлок Холмс')
        collector.set_book_genre('Шерлок Холмс', 'Детективы')
        assert collector.get_books_genre() == collector.books_genre

    @pytest.mark.parametrize('name, genre', [['Оно', 'Ужасы'], ['Шерлок Холмс', 'Детектив']])
    def test_get_books_for_children_get_correct_books_for_children(self, name, genre):
        collector = BooksCollector()
        collector.add_new_book(name)
        collector.set_book_genre(name, genre)
        collector.add_new_book('Колобок')
        collector.set_book_genre('Колобок', 'Мультфильмы')
        correct_books_for_children = ['Колобок']
        assert collector.get_books_for_children() == correct_books_for_children

    def test_add_book_in_favorites_add_one_book_correct_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.add_book_in_favorites('Оно') 
        correct_favorites = ['Оно']
        assert collector.favorites == correct_favorites

    def test_delete_book_from_favorites_book_in_favorites_book_removed(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.add_book_in_favorites('Оно') 
        collector.delete_book_from_favorites('Оно')
        correct_favorites = []
        assert collector.favorites == correct_favorites

    def test_get_list_of_favorites_books_get_correct_favorites(self):
        collector = BooksCollector()
        collector.add_new_book('Оно')
        collector.add_book_in_favorites('Оно') 
        collector.add_new_book('Война и мир')
        collector.add_book_in_favorites('Война и мир')
        correct_favorites = ['Оно', 'Война и мир']
        assert collector.get_list_of_favorites_books() == correct_favorites

