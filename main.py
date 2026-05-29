from collections import UserDict
from colorama import Fore, init

init(autoreset=True)


class Field:
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return str(self.value)


class Name(Field):
    pass


class Phone(Field):
    def __init__(self, value):
        if not self.is_valid(value):
            raise ValueError(
                "Phone must start with + and contain only digits after that.")
        super().__init__(value)

    def is_valid(value):
        return value.startswith("+") and value[1:].isdigit()


class Record:
    def __init__(self, name):
        self.name = Name(name)
        self.phones = []

    def add_phone(self, phone):
        self.phones.append(Phone(phone))

    def remove_phone(self, phone):
        self.phones = [p for p in self.phones if p.value != phone]

    def edit_phone(self, old_phone, new_phone):
        for phone in self.phones:
            if phone.value == old_phone:
                phone.value = new_phone
                return
        raise ValueError(f"Phone {old_phone} not found.")

    def find_phone(self, phone):
        for p in self.phones:
            if p.value == phone:
                return p.value
        return None

    def __str__(self):
        return f"{self.name.value}: {'; '.join(p.value for p in self.phones)}"


class AddressBook(UserDict):
    def add_record(self, record):
        self.data[record.name.value] = record

    def find(self, name):
        return self.data.get(name)

    def delete(self, name):
        if name in self.data:
            del self.data[name]


def parse_input(user_input):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args


def input_error(func):
    def inner(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except ValueError as e:
            return str(e)
        except IndexError:
            return "Enter user name."
        except KeyError:
            return "Contact not found."
    return inner


@input_error
def add_contact(args, book):
    name, phone = args
    if book.find(name):
        return f"Contact {name} already exists."
    record = Record(name)
    record.add_phone(phone)
    book.add_record(record)
    return f"Contact {name} added with phone number {phone}."


@input_error
def change_contact(args, book):
    name, phone = args
    record = book.find(name)
    if not record:
        return f"Contact {name} not found."
    if record.phones:
        old_phone = record.phones[0].value
        record.edit_phone(old_phone, phone)
    else:
        record.add_phone(phone)
    return f"Contact {name} updated with new phone number {phone}."


@input_error
def show_contact(args, book):
    name = args[0]
    record = book.find(name)
    if not record:
        return f"Contact {name} not found."
    return str(record)


@input_error
def show_all_contacts(book):
    if book.data:
        return "\n".join([str(record) for record in book.data.values()])
    return "No contacts found."


def main():
    book = AddressBook()

    print(Fore.CYAN + "Welcome to the assistant bot!")
    print(Fore.GREEN + "Available commands: \n-> hello \n-> add <name> <phone> \n-> change <name> <phone> \n-> phone <name> \n-> all \n-> close/exit")

    while True:
        user_input = input("Enter a command: ")
        if not user_input.strip():
            continue

        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print(Fore.YELLOW + "Good bye!")
            break
        elif command == "hello":
            print(Fore.GREEN + "How can I help you?")
        elif command == "add":
            print(Fore.GREEN + add_contact(args, book))
        elif command == "change":
            print(Fore.GREEN + change_contact(args, book))
        elif command == "phone":
            print(Fore.GREEN + show_contact(args, book))
        elif command == "all":
            print(Fore.GREEN + show_all_contacts(book))
        else:
            print(Fore.RED + "Invalid command.")


if __name__ == "__main__":
    main()
