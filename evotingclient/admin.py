from django.contrib import admin
from evotingclient.models import *

# Register your models here.
admin.site.register(States)
admin.site.register(Users)
admin.site.register(Announcement)
admin.site.register(Candidates)
admin.site.register(Parties)
admin.site.register(Election)