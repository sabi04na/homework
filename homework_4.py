class Contact:
    def __init__(self, name,phone_n):
        self.name = name
        self.phone_n = phone_n

    @classmethod
    def validate(cls,phone_n):
        return len(phone_n) == 10 and phone_n.isdigit()

class ContactList:
    all_contacts = []
    @classmethod
    def add_contact(cls,name,phone_n):
        if not Contact.validate(phone_n):
            raise ValueError("Номер должен содержать ровно 10 цифр")
        new_contact = Contact(name,phone_n)
        cls.all_contacts.append(new_contact)

if __name__ == '__main__':
    print(ContactList.all_contacts)

    ContactList.add_contact("舒美玉","1511018397")
    ContactList.add_contact("安水","1375930251")

    for contact in ContactList.all_contacts:
        print(contact.name, contact.phone_n)


    try:
        ContactList.all_contacts("sabi","68405")
    except ValueError as e:
        print(f'Error: {e}')