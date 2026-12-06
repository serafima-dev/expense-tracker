from category import Category
from transaction import Transaction
from expense_tracker import ExpenseTracker

from datetime import datetime

categories = [
    Category('Продукты', 'expense'),
    Category('Кафе и рестораны', 'expense'),
    Category('Транспорт', 'expense'),
    Category('Жильё', 'expense'),
    Category('Развлечения', 'expense'),
    Category('Здоровье', 'expense'),
    Category('Одежда', 'expense'),
    Category('Образование', 'expense'),
    Category('Подписки', 'expense'),
    Category('Прочее', 'expense'),

    Category('Зарплата', 'income'),
    Category('Подработка', 'income'),
    Category('Стипендия', 'income'),
    Category('Подарки', 'income'),
    Category('Инвестиции', 'income'),
    Category('Прочее', 'income')
]

tracker = ExpenseTracker(categories)

while True:
    print()
    print('---------- УЧЁТ ФИНАНСОВ ----------')
    print()
    print('''
    1. Добавить транзакцию
    2. Показать историю транзакций
    3. Редактировать транзакцию
    4. Удалить транзакцию
    5. Показать общую сумму доходов
    6. Показать общую сумму расходов
    7. Показать баланс
    8. Выход
    ''')
    try:
        number = int(input('Выберите номер действия: '))
        if number < 1 or number > 8:
            print('Выберите число от 1 до 8!')
            continue
    except ValueError:
        print('Необходимо ввести число!')
        continue

    if number == 8:
        break

    elif number == 1:
        print('''
Выберите тип транзакции:

1. Доходы
2. Расходы
        ''')
        try:
            type_choice = int(input('Выберите номер действия: '))
            if type_choice < 1 or type_choice > 2:
                print('Такой вариант отсутствует.')
                continue
        except ValueError:
            print('Необходимо ввести число!')
            continue

        if type_choice == 1:
            transaction_type = 'income'

        elif type_choice == 2:
            transaction_type = 'expense'

        target_categories = tracker.get_categories(transaction_type)
        print('Выберите категорию: ')
        for index, category in enumerate(target_categories, start=1):
            print(f'{index}. {category.name}')
        try:
            category_choice = int(input('Выберите номер категории: '))
            if category_choice < 1 or category_choice > len(target_categories):
                print('Такой категории нет.')
                continue
        except ValueError:
            print('Необходимо ввести число!')
            continue

        selected_category = target_categories[category_choice - 1]

        try:
            amount = float(input('Введите сумму транзакции: '))
            if amount <= 0:
                print('Сумма должна быть больше нуля!')
                continue
        except ValueError:
            print('Необходимо ввести число!')
            continue

        date = input('Введите дату (ДД-ММ-ГГГГ): ')
        try:
            datetime.strptime(date, '%d-%m-%Y')
        except ValueError:
            print('Дата введена некорректно!')
            continue

        description = input('Введите описание: ')

        transaction = Transaction(
            amount,
            transaction_type,
            selected_category,
            date,
            description
        )

        tracker.add_transaction(transaction)
        print('Транзакция успешно добавлена.')

    elif number == 2:
        tracker.show_transactions()

    elif number == 3:
        tracker.edit_transaction()

    elif number == 4:
        tracker.delete_transaction()

    elif number == 5:
        print(f'Сумма доходов: {tracker.get_total_income():.2f}')

    elif number == 6:
        print(f'Сумма расходов: {tracker.get_total_expenses():.2f}')

    elif number == 7:
        print(f'Текущий баланс: {tracker.get_balance():.2f}')