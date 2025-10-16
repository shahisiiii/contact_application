# myapp/services.py

from .models import Contact
from .utils import generate_slug

class ContactService:
    """
    Service class for interacting with contact objects.
    """

    @staticmethod
    def get_all_contacts():
        """
        Retrieve all contacts from the database.
        """
        return Contact.objects.all()

    @staticmethod
    def create_contact(name, email, message):
        """
        Create a new contact with the given name and email.
        """
        slug = generate_slug(name)
        return Contact.objects.create(name=name, email=email,message=message, slug=slug)

    @staticmethod
    def get_contact_by_id(contact_id):
        """
        Retrieve a contact by its ID.
        """
        return Contact.objects.get(id=contact_id)

    @staticmethod
    def update_contact(contact_id, name, email, message):
        """
        Update an existing poscontactt with the given ID.
        """
        post = Contact.objects.get(id=contact_id)
        post.name = name
        post.email = email
        post.message= message
        post.save()
        return post

    @staticmethod
    def delete_contact(contact_id):
        """
        Delete a contact by its ID.
        """
        post = Contact.objects.get(id=contact_id)
        post.delete()