from db_config import User


# 初回Message関数
def init_message():
    with open("welcome.txt", "r") as message:
        print(message.read())


# ユーザー情報表示
def display_user_info():
    for user in User.select():
        user_info_text = f"Name: {user.name} Age: {user.age}"
        print(user_info_text)


#  ユーザー追加関数
def add_user_info():
    user_name = input("New user name > ")
    user_age = input("New user age > ")

    if input_validation(user_name, user_age):
        return

    # 既存と同じ名前の時処理を中断する
    if User.select().where(User.name == user_name).exists():
        return print(f"Duplicated user name {user_name}")

    user = User(name=user_name, age=user_age)
    user.save()

    message = f"Add new user: {user.name}"
    print(message)


# ユーザー名検索
def serach_user_name():
    user_name = input("User name > ")
    # 既存と同じ名前の時処理を中断する
    user = User.select().where(User.name == user_name).first()

    if user is not None:
        print(f"Name: {user.name} Age: {user.age}")
    else:
        print(f"Sorry, {user_name} is not found")


# ユーザーの削除
def delete_user():
    user_name = input("User name > ")

    # 既存と同じ名前の時処理を中断する
    user = User.select().where(User.name == user_name).first()

    if user is not None:
        user.delete_instance()
        print(f"User {user.name} is deleted")


# ユーザーの編集
def edit_user():
    user_name = input("User name > ")

    user = User.select().where(User.name == user_name).first()

    if user is not None:
        new_user_name = input(f"New user name({user.name}) > ")
        new_user_age = input(f"New user age({user.age}) > ")

        user.name = new_user_name
        user.age = new_user_age
        user.save()

        print(f"Update user: {new_user_name}")


# バリデーション
def input_validation(input_name, input_age):

    # 名前未入力判定
    if input_name == "":
        print("User name can't be blank")
        return True

    # ２1文字以上
    if len(input_name) > 20:
        print("User name is too long(maximun is 20 characters)")
        return True

    # 年齢未入力判定
    if not input_age:
        print("age can't be blank")
        return True

    # 正の整数判例
    try:
        num = int(input_age)
        if num < 0:
            raise ValueError

    except ValueError:
        print("Age is not positive integer")
        return True

    # 120歳以上
    if int(input_age) > 120:
        print("Age is grater than 120")
        return True

    return False
