from django.db import models
from django.conf import settings 



class Category(models.Model):
    name = models.CharField(max_length = 100, unique = True)
    slug = models.SlugField(unique = True, editable = False)

    def __str__(self) -> str:
        return f'{self.name}'
    


class Ticket(models.Model):
    number = models.CharField(max_length = 12, unique = True, editable = False)
    subject = models.CharField(max_length = 200)
    description = models.TextField()
    screenshot = models.ImageField(upload_to='tickets/', blank = True)
    category = models.ForeignKey(Category, on_delete = models.PROTECT(), related_name = 'tickets')
    customer = models.ForeignKey(settings.AUTH_USER_MODEL, related_name = 'tickets')
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, null = True, blank = True, on_delete = models.SET_NULL, related_name = 'assigned_tickets')
    priority = models.CharField(default = 'normal')
    status = models.CharField(default = 'new')
    deadline = models.DateTimeField(editable = False)
    closed_at = models.DateTimeField(null = True, blank = True, editable = False)
    rating = models.PositiveSmallIntegerField(null = True, blank = True)
    is_deleted = models.BooleanField(default = False)
    deleted_at = models.DateTimeField(null = True, blank = True)
    created_at = models.DateTimeField(auto_now_add = True)
    updated_at = models.DateTimeField(auto_now = True)


    class Reply(models.Model):
        ticket = models.ForeignKey('Ticket', related_name = 'replies')
        author = models.ForeignKey(settings.AUTH_USER_MODEL, related_name = 'replies')
        text = models.TextField()
        is_internal = models.BooleanField(default = False)
        created_at = models.DateTimeField(auto_now_add = True)


    
    class CannedResponse(models.Model):
        title = models.CharField(max_length = 100)
        text = models.TextField()
        category = models.ForeignKey('Category', null = True, blank = True, on_delete = models.SET_NULL, related_name = 'canned_response')
        used_count = models.PositiveIntegerField(default = 0, editable = False)
        is_deleted = models.BooleanField(default = False)
        deleted_at = models.DateTimeField(null = True, blank = True)
        created_at = models.DateTimeField(auto_now_add = True)
        


