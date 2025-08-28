from tool import edit_user, init_message, display_user_info, add_user_info, serach_user_name, delete_user


def main():
    init_message()

    while True:
        print()
        input_text = input("Your command > ").upper()

        if input_text == "S":
            display_user_info()

        elif input_text == "A":
            add_user_info()

        elif input_text == "F":
            serach_user_name()

        elif input_text == "D":
            delete_user()

        elif input_text == "E":
            edit_user()

        elif input_text == "Q":
            print("Bye!")
            break

        else:
            message = f"{input_text}: command not found"
            print(message)


if __name__ == "__main__":
    main()
