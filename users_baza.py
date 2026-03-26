class User:
    def __init__(self, user_id, name):
        self.__user_id = user_id
        self.__name = name
        self.__access_level = "уровень доступа: user"

    # получаем доступы к данным пользователей
    def get_user_id(self):
        return self.__user_id

    def get_name(self):
        return self.__name

    def get_access_level(self):
        return self.__access_level

    # изменяем данные пользователя
    def set_name(self, new_name):
        self.__name = new_name


class Admin(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name)
        self.__admin_access_level = "дополнительный уровень доступа: admin"

    def get_admin_access_level(self):
        return self.__admin_access_level

    def add_user(self, user_list, user):
        user_list.append(user)
        print(f"Пользователь {user.get_name()} добавлен.")

    def remove_user(self, user_list, user_id):
        for user in user_list:
            if user.get_user_id() == user_id:
                user_list.remove(user)
                print(f"Пользователь {user.get_name()} удалён.")
                return
        print("Пользователь с таким ID не найден.")


# Пример работы программы
user1 = User(1, "Анна")
user2 = User(2, "Иван")
admin1 = Admin(100, "Мария")

# ОДНА общая база
users = [user1, user2, admin1]


def print_users(user_list):
    for user in user_list:
        # базовая информация
        print(user.get_user_id(), user.get_name(), user.get_access_level())

        # если это админ — печатаем доп. уровень
        if isinstance(user, Admin):
            print(user.get_user_id(), user.get_name(),user.get_admin_access_level())


print("!!! Список пользователей:")
print_users(users)

new_user = User(3, "Олег")
admin1.add_user(users, new_user)

print("\n!!! Список после добавления:")
print_users(users)

admin1.remove_user(users, 2)

print("\n!!! Список после удаления:")
print_users(users)