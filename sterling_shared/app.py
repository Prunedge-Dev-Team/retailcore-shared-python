from django.apps import AppConfig


import utils.transport
import utils.session
class SterlingSharedConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'sterling_shared'
