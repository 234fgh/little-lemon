from django.test import TestCase
from restaurant.models import Menu

class MenuTest(TestCase):
    def test_menu_creation(self):
        menu = Menu.objects.create(title="Pizza", price=10, inventory=5)
        self.assertEqual(menu.title, "Pizza")
