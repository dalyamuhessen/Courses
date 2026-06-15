from django.db import models

class CourseManager(models.Manager):
    def validation(self,postDate):
        errors={}
        if len(postDate.get('name',''))<=5:
            errors['name']="Course name must be more than 5 characters."
        if len(postDate.get('description',''))<=15:
            errors['description']="Description must be more than 15 characters."
        return errors

class Course(models.Model):
    name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    objects = CourseManager()

    def __str__(self):
        return self.name

class Description(models.Model):
    content = models.TextField()
    course = models.OneToOneField(
        Course,
        on_delete=models.CASCADE,
        related_name='description'
    )

    def __str__(self):
     return f"Description for {self.course.name}"
 