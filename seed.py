from django.core.management.base import BaseCommand
from shop.models import Dish

class Command(BaseCommand):
    help = "Add sample dishes"
    def handle(self, *args, **options):
        for name, cat, price, desc, pop in [
            ("Paneer Tikka", "Starters", 260, "Char-grilled cottage cheese, mint chutney.", True),
            ("Chicken 65", "Starters", 280, "Crisp fried chicken with curry leaves.", True),
            ("Hyderabadi Chicken Biryani", "Main Course", 340, "Dum-cooked basmati, saffron, raita.", True),
            ("Dal Makhani", "Main Course", 240, "Black lentils simmered with butter.", False),
            ("Butter Naan", "Main Course", 60, "Tandoor bread brushed with butter.", False),
            ("Double Ka Meetha", "Desserts", 150, "Bread pudding with saffron milk.", True),
            ("Gulab Jamun", "Desserts", 120, "Two warm milk dumplings in syrup.", False),
            ("Masala Chai", "Beverages", 50, "Spiced milk tea.", False),
            ("Fresh Lime Soda", "Beverages", 90, "Sweet, salted or both.", False),
        ]:
            Dish.objects.get_or_create(name=name, defaults=dict(category=cat, price=price, description=desc, popular=pop))
        self.stdout.write("Sample menu ready.")
