from django.db import models
from django.contrib.auth.models import User

class SportsCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)  # Name of the category (Indoor/Outdoor)
    image_url = models.ImageField(upload_to='images/')   # Image for button

class Sport(models.Model):
    name = models.CharField(max_length=100)  # Stores the name of the sport (e.g., "Badminton")
    category = models.CharField(
        max_length=100, 
        choices=[('Indoor', 'Indoor'), ('Outdoor', 'Outdoor')]  # Dropdown with only two options
    )
    image_url = models.ImageField(upload_to='images/')   # Stores the image filename

    def __str__(self):
        return self.name  # Returns the sport name when printed

class Level(models.Model):
    sport = models.ForeignKey(Sport, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)  # Example: "Level 1", "Level 2"

    def __str__(self):
        return f"{self.sport.name} - {self.name}"

class Quiz(models.Model):
    sport = models.ForeignKey(Sport, on_delete=models.CASCADE)
    level = models.ForeignKey(Level, on_delete=models.CASCADE)  # Link question to a level
    question = models.TextField()
    option1 = models.CharField(max_length=200)
    option2 = models.CharField(max_length=200)
    option3 = models.CharField(max_length=200)
    option4 = models.CharField(max_length=200)
    correct_option = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)  # New field for explanation


    def __str__(self):
        return f"{self.question} ({self.sport.name} - {self.level.name})"


class Scoreboard(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)  # Allow null for now
    sport = models.ForeignKey(Sport, on_delete=models.CASCADE)
    level = models.ForeignKey(Level, on_delete=models.CASCADE)
    percentage = models.FloatField()
    speed = models.CharField(max_length=20)  # ✅ Change from FloatField to CharField
    feedback = models.TextField()

    def __str__(self):
        return f"{self.user.username if self.user else 'Anonymous'} - {self.percentage}%"

class SportFact(models.Model):
    sport = models.ForeignKey(Sport, on_delete=models.CASCADE)
    level = models.ForeignKey(Level, on_delete=models.CASCADE)  # New field for level
    fact_text = models.TextField()

    def __str__(self):
        return f"Fact for {self.sport.name} ({self.level.name}): {self.fact_text[:30]}"
