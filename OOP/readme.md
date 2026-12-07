## Tasks

### 🔒 Инкапсуляция
1. Банковский счёт\
Класс BankAccount с балансом, который нельзя изменить напрямую. Методы deposit, withdraw, свойство balance (только чтение). Запретить отрицательные суммы и уход в минус (своё исключение InsufficientFundsError).


2. Валидируемый пользователь\
Класс User с email, age, password. Через @property и сеттеры валидировать email (формат), возраст (0–150). Пароль хранить только в виде хеша, геттера пароля быть не должно, только метод check_password(raw).


3. Температура с единицами измерения\
Класс Temperature: внутри хранится только Кельвин. Свойства celsius, fahrenheit, kelvin с геттерами и сеттерами. Значение ниже абсолютного нуля должно выбрасывать исключение.


4. Корзина покупок\
Класс ShoppingCart: список товаров скрыт, наружу отдаётся только неизменяемое представление (tuple или копия). Методы add_item, remove_item, total. Вопрос на подумать: почему нельзя просто вернуть self._items?


5. Неизменяемая точка и денежная сумма (Value Object)\
Класс Money(amount, currency): неизменяемый (__slots__ или frozen dataclass), сравнение по значению, __hash__, сложение только одинаковых валют, иначе CurrencyMismatchError. Все операции возвращают новый объект.

### 🧩 Абстракция
1. Фигуры\
Абстрактный класс Shape (через abc.ABC) с абстрактными area() и perimeter(). Реализуй Circle, Rectangle, Triangle. Убедись, что Shape() инстанцировать нельзя.


2. Хранилище данных\
Абстрактный интерфейс Storage с методами save(key, data), load(key), delete(key). Реализации: InMemoryStorage, FileStorage (JSON-файлы). Клиентский код должен работать с Storage, не зная реализацию.


3. Платёжные системы\
Абстрактный PaymentProcessor с pay(amount) и refund(transaction_id). Реализации: CardProcessor, PayPalProcessor, CryptoProcessor. Сервис Checkout принимает любой процессор (dependency injection).


4. Уведомления\
Абстрактный Notifier с методом send(recipient, message). Реализации: EmailNotifier, SmsNotifier, TelegramNotifier (можно с заглушками вместо реальных вызовов). Добавь абстрактное свойство channel_name.


5. Шаблонный метод для обработки данных\
Абстрактный DataPipeline с готовым методом run() (extract → transform → load) и абстрактными шагами. Реализуй CsvToJsonPipeline и ApiToDbPipeline. Метод run() переопределять нельзя по замыслу (задокументируй это).

### 🧬 Наследование
1. Сотрудники\
Базовый Employee (имя, зарплата, метод calculate_pay()). Наследники: Manager (бонус от размера команды), Developer (надбавка за грейд), Intern (фикс). Используй super().__init__().


2. Транспорт\
Иерархия Vehicle → Car, Motorcycle, Truck → ElectricCar. Общие атрибуты в базовом классе, специфичные в наследниках. Реализуй метод __repr__ один раз в базе, чтобы он работал для всех.


3. Множественное наследование и MRO\
Создай миксины JsonMixin (to_json()), LoggingMixin (логирует вызовы методов), ValidationMixin. Скомбинируй их в классе Product. Выведи Product.__mro__ и объясни порядок. Реши «ромбовидную» проблему с super().


4. Своя иерархия исключений\
Базовое AppError → ValidationError, NotFoundError, PermissionDeniedError → у каждого свой код ошибки и сообщение. Функция-обработчик, которая ловит AppError и по типу возвращает нужный HTTP-подобный ответ.


5. Расширение встроенного типа\
Класс TypedList(list), принимающий только элементы заданного типа. Переопредели append, extend, insert, __setitem__, __add__, чтобы валидация была везде. Подумай: почему иногда лучше композиция вместо наследования от list, и сделай вторую версию через collections.UserList или композицию.

### 🎭 Полиморфизм
1. Звуки животных\
Классы Dog, Cat, Cow, Duck с общим методом speak(). Функция make_all_speak(animals) работает с любым списком, не проверяя типы через isinstance.


2. Перегрузка операторов: вектор\
Класс Vector2D: __add__, __sub__, __mul__ (на скаляр и скалярное произведение на вектор), __eq__, __abs__, __repr__, __bool__, __iter__. Поддержка scalar * vector через __rmul__.


3. Duck typing: обработчики файлов\
Нет общего базового класса. Реализуй CsvReader, JsonReader, XmlReader, у каждого метод read(path). Опиши контракт через typing.Protocol и покажи, что функция load(reader: Reader) проходит проверку mypy.


4. Стратегии скидок\
Разные правила скидок: PercentageDiscount, FixedDiscount, BuyOneGetOneDiscount, NoDiscount. Класс Order принимает любую стратегию и считает итог. Добавление новой скидки не должно менять Order (принцип Open/Closed).


5. Полиморфные контейнерные и сравнивающие методы\
Класс Version (например "1.2.10") с поддержкой <, >, == и сортировкой через functools.total_ordering. Затем реализуй __getitem__, __len__, __contains__ для класса Playlist так, чтобы он вёл себя как последовательность (индексы, срезы, in, for).