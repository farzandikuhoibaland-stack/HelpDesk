from django.db import models

class FaqArticle(models.Model):
    question = models.CharField(max_length = 200)
    slug = models.SlugField(unique = True, editable = False)
    answer = models.TextField()
    category = models.ForeignKey('tickets.Category', on_delete=models.PROTECT, related_name='faq_articles')
    is_published = models.BooleanField(default=True)
    views = models.PositiveIntegerField(default=0)
    is_deleted = models.BooleanField(default=False)
    deleted_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

