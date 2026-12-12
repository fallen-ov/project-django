from django.apps import AppConfig

class InshopConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'inshop'

    def ready(self):
        import inshop.signals