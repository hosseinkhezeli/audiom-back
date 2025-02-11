from django.db import models
from django.contrib.auth import get_user_model

from base.models import BaseModel
from feedback.consts import FeedbackType


User = get_user_model()


class Feedback(BaseModel):
    subject = models.CharField(max_length=25, choices=FeedbackType.choices)
    text = models.TextField()
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="feedbacks", null=True
    )
    email = models.EmailField(null=True)