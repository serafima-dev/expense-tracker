from datetime import datetime

class ExpenseTracker:

    def __init__(self, categories):
        self.transactions = []
        self.categories = categories

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def show_transactions(self):
        if not self.transactions:
            print('Список транзакций пуст.')
            return
        
        print()
        print('История транзакций:')
        print('-' * 60)
        print(f"{'Дата':<12}{'Тип':<12}{'Категория':<18}{'Сумма':>10}")
        print('-' * 60)

        for transaction in self.transactions:
            transaction_type = 'Доходы' if transaction.transaction_type == 'income' else 'Расходы'
            print(
                f'{transaction.date:<12}'
                f'{transaction_type:<12}'
                f'{transaction.category.name:<18}'
                f'{transaction.amount:>10.2f}'
                )
        print('-' * 60)

    def delete_transaction(self):
        if not self.transactions:
            print('Список транзакций пуст.')
            return
        
        try:
            number = int(input('Введите номер транзакции: '))

            if number < 1:
                print('Номер транзакции должен быть положительным!')
                return
            self.transactions.pop(number - 1)
        except ValueError:
            print('Необходимо ввести число!')
        except IndexError:
            print('Транзакция с таким номером отсутствует.')

    def edit_transaction(self):
        if not self.transactions:
            print('Список транзакций пуст.')
            return
        
        try:
            number = int(input('Введите номер транзакции для редактирования: '))
            if number < 1:
                print('Номер транзакции должен быть положительным!')
                return
            transaction = self.transactions[number - 1]
        except ValueError:
            print('Необходимо ввести число!')
            return
        except IndexError:
            print('Транзакция с таким номером отсутствует.')
            return

        print('''
        Что вы хотите изменить?

        1. Сумму
        2. Тип транзакции
        3. Категорию
        4. Дату
        5. Описание
        6. Отмена
        ''')
        try:
            choice = int(input('Выберите номер действия: '))
            if choice < 1 or choice > 6:
                print('Укажите цифру от 1 до 6.')
                return
        except ValueError:
            print('Необходимо ввести число!')
            return

        if choice == 1:
            try:
                new_amount = float(input('Введите новую сумма: '))
                if new_amount <= 0:
                    print('Сумма должна быть больше нуля!')
                    return
                transaction.amount = new_amount
            except ValueError:
                print('Необходимо ввести число!')
                return 

        elif choice == 2:
            print('''
            Выберите новый тип транзакции:

            1. Доходы
            2. Расходы
            ''')
            new_type = input('Выберите номер действия: ')
            if new_type == '1':
                new_type = 'income'
            elif new_type == '2':
                new_type = 'expense'
            else:
                print('Такого варианта нет!')
                return
            categories = self.get_categories(new_type)
            print('Выберите новую категорию:')
            for index, category in enumerate(categories, start=1):
                print(f'{index}. {category.name}')
            try:
                category_number = int(input('Введите номер категории: '))
                if 1 > category_number or category_number > len(categories):
                    print('Такого варианта нет!')
                    return
            except ValueError:
                print('Необходимо ввести число!')
                return
            transaction.transaction_type = new_type
            transaction.category = categories[category_number - 1]

        elif choice == 3:
            categories = self.get_categories(transaction.transaction_type)
            print('Выберите новую категорию:')
            for index, category in enumerate(categories, start=1):
                print(f'{index}. {category.name}')
            try:
                number = int(input('Введите номер категории: '))
                if 1 > number or number > len(categories):
                    print('Такого варианта нет!')
                    return
            except ValueError:
                print('Необходимо ввести число!')
                return
            transaction.category = categories[number - 1]

        elif choice == 4:
            new_date = input('Введите новую дату (ДД-ММ-ГГГГ): ')
            try:
                datetime.strptime(new_date, '%d-%m-%Y')
            except ValueError:
                print('Дата введена некорректно!')
                return
            transaction.date = new_date

        elif choice == 5:
            new_description = input('Введите новое описание: ')
            transaction.description = new_description

        elif choice == 6:
            print('Редактирование отменено.')
            return

        print('Транзакция успешно отредактирована!')

    def get_balance(self):
        return self.get_total_income() - self.get_total_expenses() 

    def get_total_income(self):
        total = 0
        for transaction in self.transactions:
            if transaction.transaction_type == 'income':
                total += transaction.amount
        return total

    def get_total_expenses(self):
        total = 0
        for transaction in self.transactions:
            if transaction.transaction_type == 'expense':
                total += transaction.amount
        return total

    def get_categories(self, transaction_type):
        target_categories = []
        for category in self.categories:
            if transaction_type == category.transaction_type:
                target_categories.append(category)
        return target_categories    