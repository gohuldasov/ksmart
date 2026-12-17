from django.shortcuts import render
from feedback.models import Feedback
import datetime
# Create your views here.


def view_feedback(request):
    obj = Feedback.objects.all()
    context = {
        'x' : obj
    }
    return render(request, 'feedback/feedback_view.html',context)

