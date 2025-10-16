import datetime

class OnlineSalesRegisterCollector:

    def __init__(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70, 'капуста': 70, 'сосиски': 30, 'огурцы': 50, 'помидоры': 70, 'пиво': 2.0, 'арбуз': 10, 'ветчина': 100, 'яблоки': 60}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10,'капуста': 20, 'сосиски': 20, 'огурцы': 20, 'помидоры': 20, 'пиво': 2.0, 'арбуз': 20, 'ветчина': 20, 'яблоки': 20}

    @property
    def get_name_items(self):
        return self.__name_items
    
    @property
    def get_number_items(self):
        return self.__number_items
    
    def add_item_to_cheque(self, name):
        if len(name) == 0 or len(name)>40:
            print('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__name_items.append(name)
            self.__number_items += 1

    def delete_item_from_check(self, name):
        if name not in self.__name_items:
            raise NameError('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -= 1

    def check_amount(self):
        total = []
        for i in self.__name_items:
            total.append(self.__item_price[i])
        if len(self.__name_items) > 10:
            return sum(total)*0.9
        else:
            return sum(total)
    
    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        for i in self.__name_items:
            if self.__tax_rate[i] == 20:
                twenty_percent_tax.append(i)
                total.append(self.__item_price[i])
        if len(total) > 10:
            return (sum(total)*0.9)*0.2
        else:
            return sum(total)*0.2
    
    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        for i in self.__name_items:
            if self.__tax_rate[i] == 10:
                ten_percent_tax.append(i)
                total.append(self.__item_price[i])
        if len(total) > 10:
            return (sum(total)*0.9)*0.1
        else:
            return sum(total)*0.1
        
    def total_tax(self):
        return self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()
    
    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) is not int:
            raise ValueError('Необходимо ввести цифры')
        elif len(str(telephone_number)) > 10:
            raise ValueError('Необходимо ввести 10 цифр после "+7"')
        else:
            return f'+7{telephone_number}'
    
    @staticmethod
    def get_date_and_time():
        date_and_time = []
        date = []
        now = datetime.datetime.now()
        date.append(['часы', (lambda x: x.hour)(now)])
        date.append(['минуты', (lambda x: x.minute)(now)])
        date.append(['день', (lambda x: x.day)(now)])
        date.append(['месяц', (lambda x: x.month)(now)])
        date.append(['год', (lambda x: x.year)(now)])
        for i in date:
           date_and_time.append(f"{i[0]}: {i[1]}")
        return date_and_time
       
        
a = OnlineSalesRegisterCollector()
a.add_item_to_cheque('чипсы')
a.add_item_to_cheque('кефир')
a.add_item_to_cheque('пиво')
a.add_item_to_cheque('капуста')
a.add_item_to_cheque('ветчина')
a.add_item_to_cheque('огурцы')
a.add_item_to_cheque('яблоки')
a.add_item_to_cheque('чипсы')
a.add_item_to_cheque('кола')
a.add_item_to_cheque('печенье')
a.add_item_to_cheque('помидоры')
a.add_item_to_cheque('арбуз')
print(a.get_name_items)
print(a.get_number_items)
print(a.check_amount())
print(a.ten_percent_tax_calculation())
print(a.twenty_percent_tax_calculation())
print(a.total_tax())
a.delete_item_from_check('чипсы')
print(a.get_name_items)
print(a.get_number_items)
OnlineSalesRegisterCollector.get_date_and_time()