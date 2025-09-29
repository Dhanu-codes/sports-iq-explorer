from django.contrib import admin
from .models import SportsCategory,Sport,Level, Quiz,Scoreboard,SportFact

admin.site.register(SportsCategory)
admin.site.register(Sport)
admin.site.register(Level)
admin.site.register(Quiz)
admin.site.register(Scoreboard)
admin.site.register(SportFact)