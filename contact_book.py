class ContactBook:
    def __init__(self, storage):
        self.storage = storage

    def add_contact(self, name, phone):
        self.storage.save_contact(name, phone)

    def get_contacts(self):
        return self.storage.load_contacts()

    def edit_contact(self, index, name, phone):
        self.storage.edit_contact(index, name, phone)

    def delete_contact(self, index):
        self.storage.delete_contact(index)