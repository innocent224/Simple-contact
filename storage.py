import json
import os

class Storage:
    def __init__(self, filename='contacts.json'):
        self.filename = filename

    def save_contact(self, name, phone):
        contacts = self.load_contacts()
        contacts.append({'name': name, 'phone': phone})
        with open(self.filename, 'w') as f:
            json.dump(contacts, f)

    def load_contacts(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, 'r') as f:
            return json.load(f)

    def edit_contact(self, index, name, phone):
        contacts = self.load_contacts()
        if 0 <= index < len(contacts):
            contacts[index] = {'name': name, 'phone': phone}
            with open(self.filename, 'w') as f:
                json.dump(contacts, f)

    def delete_contact(self, index):
        contacts = self.load_contacts()
        if 0 <= index < len(contacts):
            contacts.pop(index)
            with open(self.filename, 'w') as f:
                json.dump(contacts, f)